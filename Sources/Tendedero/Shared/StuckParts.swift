import Foundation

/// A view's pixels: four bytes each, the colour channels first in the same
/// order in every view, rows top first.
struct StuckPixels: Equatable {
    var width: Int
    var height: Int
    var bytesPerRow: Int
    var bytes: [UInt8]
}

/// What stays put on a page while it scrolls, like a column that sticks
/// beside the reviews or a button that floats over the page. A picture of
/// the whole page is made of the rows each view adds, so such a part would
/// show again at every seam, whole or cut. It is found by comparing a view
/// with the one before and the one after it, the page moved between them,
/// and is painted over in the later views with the colour beside it, so it
/// shows once, where it first was. A part that lets go of its place, as a
/// column that sticks does at the end of its column, is followed to where
/// it went and painted over there too.
enum StuckParts {
    /// A view beside the one cleaned: its pixels, how far the page moved
    /// between the two, in rows, and whether it was taken after it.
    struct Neighbour {
        var pixels: StuckPixels
        var shift: Int
        var later: Bool
    }

    /// The side of a block, in pixels: small enough to follow a part's
    /// edges, large enough that a few changed pixels do not count.
    static let block = 8
    /// How far a colour may drift and still count as the same, as
    /// `PageStitch.same` allows.
    static let tolerance = 6
    /// How many blocks apart two blocks that stayed put may be and still
    /// belong to one part, like the lines of one card.
    static let reach = 4
    /// The fewest blocks a part must be seen to stay put in, where the
    /// page's move could be checked: fewer is a caret, or two views that
    /// happen to agree.
    static let least = 6

    /// One block of a view.
    struct Cell: Equatable, Hashable {
        var column: Int
        var row: Int
    }

    /// A part that stayed put in a view, in its pixels and blocks.
    struct Part: Equatable {
        var x: Range<Int>
        var y: Range<Int>
        /// The blocks painted over: what stayed put, what changed in place
        /// within it, and the plain blocks round it.
        var blocks: [Cell]
        /// The blocks with something on them that stayed put: the part
        /// itself, looked for again in the next view should it let go.
        var marks: [Cell]
    }

    /// What was painted over in a view, and the parts that stayed put in
    /// it, for the next view to look for should they let go of their place.
    struct Cleaned {
        var painted: Bool
        var parts: [Part]
    }

    /// Paints over, in `rows` of `view`, what stayed where it was beside
    /// its neighbours while the page moved, like a column that sticks, with
    /// the colour beside it.
    /// - Parameters:
    ///   - foot: rows at the window's foot whose parts stay, like a chat
    ///     button or a bar there: given for the last view, where they show
    ///     once, at the end of the page.
    ///   - bars: rows at the window's top and foot that stay put across its
    ///     whole width, like the browser's toolbar and a site's header,
    ///     which are never part of the page and never painted.
    ///   - held: the parts that stayed put in the view before, as found when
    ///     it was cleaned; one that let go of its place moved less than the
    ///     page, and is painted over where it went.
    static func clean(_ view: inout StuckPixels, beside neighbours: [Neighbour], rows: Range<Int>, foot: Int = 0,
                      bars: (top: Int, bottom: Int) = (0, 0), held: [Part] = []) -> Cleaned {
        let rows = rows.clamped(to: 0..<max(0, view.height))
        let neighbours = neighbours.filter { fits($0.pixels) && $0.pixels.width == view.width
            && $0.pixels.height == view.height && $0.shift > 0 }
        guard fits(view), !neighbours.isEmpty else { return Cleaned(painted: false, parts: []) }
        let looks = Looks(view, beside: neighbours, bars: bars)
        // Every part and the colour beside it are found before any is
        // painted, so each is read from the view as it was taken.
        var paints: [(rects: [Rect], colours: [Int: [UInt8]])] = []
        var kept: [Part] = []
        for part in parts(looks, in: view) {
            if foot > 0, part.y.upperBound >= view.height - foot, part.y.lowerBound >= view.height / 2 { continue }
            kept.append(part)
            guard part.y.overlaps(rows) else { continue }
            paints.append((part.blocks.map { Rect(cell: $0, view: view) },
                           fills(beside: part.x, part.y.clamped(to: rows), in: view)))
        }
        if let before = neighbours.first(where: { !$0.later }) {
            for part in held {
                guard let gone = letGo(part, from: before, in: view) else { continue }
                let y = (part.y.lowerBound - gone)..<(part.y.upperBound - gone)
                guard y.overlaps(rows) else { continue }
                // Only where the part, or what was round it, is now.
                let rects = part.blocks.map { Rect(cell: $0, view: view).moved(by: -gone).matching(before.pixels, by: gone) }
                paints.append((rects, fills(beside: part.x, y.clamped(to: rows), in: view)))
            }
        }
        var painted = false
        for (rects, colours) in paints where paint(rects, colours: colours, rows: rows, in: &view) { painted = true }
        return Cleaned(painted: painted, parts: kept)
    }

    /// Whether a view's bytes hold its rows.
    static func fits(_ pixels: StuckPixels) -> Bool {
        pixels.width > 0 && pixels.height > 0 && pixels.bytesPerRow >= pixels.width * 4
            && pixels.bytes.count >= pixels.bytesPerRow * (pixels.height - 1) + pixels.width * 4
    }

    // MARK: What each block tells

    /// For each block of a view, beside its neighbours: whether it is where
    /// it was in one (`still`); whether it is where the page's move brought
    /// it in one where that can be told (`follows`), as the page's own
    /// content is; whether that could be told in any (`checked`); and
    /// whether it has something on it (`shown`). For a block where it was,
    /// the move is also told by the view itself: had it moved with the
    /// page, the view would show it again as far from it as the page moved,
    /// as a rule down the page or the edge of a column does.
    struct Looks {
        let columns: Int
        let rows: Int
        var still: [Bool]
        var follows: [Bool]
        var checked: [Bool]
        var shown: [Bool]
        /// Block rows in the bars, which never count.
        var barred: [Bool]

        init(_ view: StuckPixels, beside neighbours: [Neighbour], bars: (top: Int, bottom: Int)) {
            let block = StuckParts.block
            let columns = (view.width + block - 1) / block, rows = (view.height + block - 1) / block
            let count = columns * rows
            var still = [Bool](repeating: false, count: count)
            var follows = still, checked = still, shown = still
            for row in 0..<rows {
                for column in 0..<columns {
                    shown[row * columns + column] = Self.isShown(view, Cell(column: column, row: row))
                }
            }
            for neighbour in neighbours {
                // Where the page's move takes a row of this view in the other.
                let delta = neighbour.later ? -neighbour.shift : neighbour.shift
                for row in 0..<rows {
                    let top = row * block, bottom = min(top + block, view.height)
                    let inView = top + delta >= 0 && bottom + delta <= view.height
                    let inItself = top - delta >= 0 && bottom - delta <= view.height
                    for column in 0..<columns {
                        let cell = Cell(column: column, row: row), i = row * columns + column
                        let isStill = Self.same(view, neighbour.pixels, cell, top: top, moved: 0)
                        if isStill { still[i] = true }
                        if inView {
                            checked[i] = true
                            if !follows[i], Self.same(view, neighbour.pixels, cell, top: top, moved: delta) {
                                follows[i] = true
                            }
                        }
                        // Where it was in the other, so what the other shows
                        // there this view shows too: had that moved with the
                        // page, this view shows it again `delta` rows up.
                        if isStill, inItself {
                            checked[i] = true
                            if !follows[i], Self.same(view, view, cell, top: top, moved: -delta) { follows[i] = true }
                        }
                    }
                }
            }
            self.columns = columns
            self.rows = rows
            self.still = still
            self.follows = follows
            self.checked = checked
            self.shown = shown
            barred = (0..<rows).map { row in row * block < bars.top || (row + 1) * block > view.height - bars.bottom }
        }

        func index(_ cell: Cell) -> Int { cell.row * columns + cell.column }

        /// A block that stayed put: where it was in a neighbour, with
        /// something on it, and nowhere the page's move brought it.
        func stuck(_ cell: Cell) -> Bool {
            let i = index(cell)
            return !barred[cell.row] && still[i] && shown[i] && !follows[i]
        }

        /// A block that changed in place: neither where it was nor where the
        /// page's move would bring it, wherever that can be told, like the
        /// highlighted line of a list that sticks.
        func changing(_ cell: Cell) -> Bool {
            let i = index(cell)
            return !barred[cell.row] && !still[i] && checked[i] && !follows[i] && shown[i]
        }

        /// The block in `cell`'s column whose top is row `top` of the view
        /// shows what the other showed `moved` rows lower.
        static func same(_ view: StuckPixels, _ other: StuckPixels, _ cell: Cell, top: Int, moved: Int) -> Bool {
            let block = StuckParts.block, tolerance = StuckParts.tolerance
            let ys = max(0, top)..<min(top + block, view.height)
            let xs = (cell.column * block)..<min(cell.column * block + block, view.width)
            guard !ys.isEmpty, ys.lowerBound + moved >= 0, ys.upperBound + moved <= other.height else { return false }
            return view.bytes.withUnsafeBufferPointer { v in
                other.bytes.withUnsafeBufferPointer { o in
                    for y in ys {
                        for x in xs {
                            let i = y * view.bytesPerRow + x * 4, j = (y + moved) * other.bytesPerRow + x * 4
                            if abs(Int(v[i]) - Int(o[j])) > tolerance || abs(Int(v[i + 1]) - Int(o[j + 1])) > tolerance
                                || abs(Int(v[i + 2]) - Int(o[j + 2])) > tolerance { return false }
                        }
                    }
                    return true
                }
            }
        }

        /// Something on the block: its light and dark more than a little
        /// apart.
        static func isShown(_ view: StuckPixels, _ cell: Cell) -> Bool {
            let block = StuckParts.block
            let ys = (cell.row * block)..<min(cell.row * block + block, view.height)
            let xs = (cell.column * block)..<min(cell.column * block + block, view.width)
            var low = Int.max, high = Int.min
            for y in ys {
                for x in xs {
                    let i = y * view.bytesPerRow + x * 4
                    let luma = (Int(view.bytes[i]) * 2 + Int(view.bytes[i + 1]) * 5 + Int(view.bytes[i + 2])) / 8
                    low = min(low, luma)
                    high = max(high, luma)
                }
            }
            return high - low > 12
        }
    }

    // MARK: Parts

    /// The parts that stayed put: blocks seen to stay put where the page's
    /// move could be checked, near enough to each other to be one thing,
    /// like the lines and the edge of one card, and enough of them not to be
    /// chance. A rule down the page, or the edge of a column, moves with it
    /// wherever that can be checked. Where it cannot, blocks that stayed
    /// where they were join a part only within its own columns, so a rule
    /// beside a card is never taken for it. Each part covers those blocks,
    /// what changed in place among them, and the ones round them that are
    /// where they were.
    /// Left out: one most of the window wide and tall, and one most of the
    /// window tall with something on nearly all of it, like a background or
    /// a picture that stays as the page moves over it.
    static func parts(_ looks: Looks, in view: StuckPixels) -> [Part] {
        func seen(_ cell: Cell) -> Bool { looks.checked[looks.index(cell)] }
        // Blocks within reach of one in `members`, that `joins` lets in.
        func grow(_ members: inout [Cell], _ taken: inout Set<Cell>, joins: (Cell) -> Bool) {
            var queue = members
            while let cell = queue.popLast() {
                for r in max(0, cell.row - reach)...min(looks.rows - 1, cell.row + reach) {
                    for c in max(0, cell.column - reach)...min(looks.columns - 1, cell.column + reach) {
                        let near = Cell(column: c, row: r)
                        guard looks.stuck(near), joins(near), !taken.contains(near) else { continue }
                        taken.insert(near)
                        members.append(near)
                        queue.append(near)
                    }
                }
            }
        }
        var taken = Set<Cell>()
        var parts: [Part] = []
        for row in 0..<looks.rows {
            for column in 0..<looks.columns {
                let start = Cell(column: column, row: row)
                guard looks.stuck(start), seen(start), !taken.contains(start) else { continue }
                var members = [start]
                taken.insert(start)
                grow(&members, &taken) { seen($0) }
                guard members.count >= least else { continue }
                let span = (members.map(\.column).min()! - 1)...(members.map(\.column).max()! + 1)
                grow(&members, &taken) { span.contains($0.column) }
                let columns = members.map(\.column), rows = members.map(\.row)
                let left = max(0, columns.min()! - 1), right = min(looks.columns - 1, columns.max()! + 1)
                let top = max(0, rows.min()! - 1), bottom = min(looks.rows - 1, rows.max()! + 1)
                let x = (left * block)..<min((right + 1) * block, view.width)
                let y = (top * block)..<min((bottom + 1) * block, view.height)
                if x.count * 10 > view.width * 6, y.count * 10 > view.height * 4 { continue }
                let inside = (top...bottom).flatMap { r in (left...right).map { Cell(column: $0, row: r) } }
                let busy = inside.filter { looks.shown[looks.index($0)] }.count
                if y.count * 2 > view.height, busy * 10 >= inside.count * 9 { continue }
                // What changed in place counts within the part itself, not in
                // the margin round it, where a block may hold the page too.
                let core = (rows.min()!...rows.max()!, columns.min()!...columns.max()!)
                let blocks = inside.filter { cell in
                    !looks.barred[cell.row] && (looks.still[looks.index(cell)]
                        || (looks.changing(cell) && core.0.contains(cell.row) && core.1.contains(cell.column)))
                }
                parts.append(Part(x: x, y: y, blocks: blocks, marks: members))
            }
        }
        return parts
    }

    /// How far a part that stayed put in the view before moved up in this
    /// one, when it moved, yet less than the page did: it let go of its
    /// place, as a column that sticks does at the end of its column. Nil
    /// when it is not found so: still where it was, nowhere, or at more than
    /// one place, as a pattern that repeats is.
    static func letGo(_ part: Part, from before: Neighbour, in view: StuckPixels) -> Int? {
        let marks = part.marks.filter { Looks.isShown(before.pixels, $0) }
        guard marks.count >= least, before.shift > 1 else { return nil }
        // Whether most of the part shows `moved` rows higher in this view.
        func found(_ moved: Int) -> Int? {
            var compared = 0, matched = 0
            for cell in marks {
                let top = cell.row * block - moved
                guard top >= 0, top + block <= view.height else { continue }
                compared += 1
                if Looks.same(view, before.pixels, cell, top: top, moved: moved) { matched += 1 }
                // Most must match: a few that do are chance.
                if compared - matched > compared / 5 + 2 { return nil }
            }
            return compared >= least && matched * 5 >= compared * 4 ? matched : nil
        }
        guard found(0) == nil else { return nil }
        var places: [Int] = []
        for moved in 1..<before.shift where found(moved) != nil {
            // A run of moves a row or two apart is one place, found more
            // than once as rows round.
            if let last = places.last, moved - last <= 2 { continue }
            places.append(moved)
            if places.count > 1 { return nil }
        }
        return places.first
    }

    // MARK: Painting

    /// Pixels to paint, in a view.
    struct Rect {
        var x: Range<Int>
        var y: Range<Int>
        /// Only the pixels that are these, that many rows lower: the part
        /// as it was before it let go, and what was round it.
        var match: (pixels: StuckPixels, lower: Int)?

        init(cell: Cell, view: StuckPixels) {
            x = (cell.column * block)..<min(cell.column * block + block, view.width)
            y = (cell.row * block)..<min(cell.row * block + block, view.height)
        }

        func moved(by rows: Int) -> Rect {
            var moved = self
            moved.y = (y.lowerBound + rows)..<(y.upperBound + rows)
            return moved
        }

        func matching(_ pixels: StuckPixels, by rows: Int) -> Rect {
            var only = self
            only.match = (pixels, rows)
            return only
        }
    }

    /// Paints the rects, in the rows `colours` has and `rows` allows, row by
    /// row with the colour beside the part, as the page shows there when
    /// nothing sticks. True when any pixel was painted.
    static func paint(_ rects: [Rect], colours: [Int: [UInt8]], rows: Range<Int>,
                      in view: inout StuckPixels) -> Bool {
        let width = view.width, height = view.height, perRow = view.bytesPerRow
        var painted = false
        view.bytes.withUnsafeMutableBufferPointer { bytes in
            for rect in rects {
                for y in rect.y.clamped(to: rows.clamped(to: 0..<height)) {
                    guard let colour = colours[y] else { continue }
                    for x in rect.x.clamped(to: 0..<width) {
                        let i = y * perRow + x * 4
                        if let match = rect.match {
                            let from = y + match.lower
                            guard from >= 0, from < match.pixels.height else { continue }
                            let j = from * match.pixels.bytesPerRow + x * 4, was = match.pixels.bytes
                            guard abs(Int(bytes[i]) - Int(was[j])) <= tolerance,
                                  abs(Int(bytes[i + 1]) - Int(was[j + 1])) <= tolerance,
                                  abs(Int(bytes[i + 2]) - Int(was[j + 2])) <= tolerance else { continue }
                        }
                        bytes[i] = colour[0]
                        bytes[i + 1] = colour[1]
                        bytes[i + 2] = colour[2]
                        bytes[i + 3] = colour[3]
                        painted = true
                    }
                }
            }
        }
        return painted
    }

    /// The colour beside a part in each of these rows: the one most of the
    /// pixels just left and right of it have in that row, when most agree,
    /// else the one most have all down its sides, so text beside it does
    /// not streak the colour. For a part the window's whole width, the row
    /// just above or below it.
    static func fills(beside x: Range<Int>, _ rows: Range<Int>, in view: StuckPixels) -> [Int: [UInt8]] {
        func pixel(_ x: Int, _ y: Int) -> [UInt8] {
            let i = y * view.bytesPerRow + x * 4
            return Array(view.bytes[i..<(i + 4)])
        }
        let sides = (1...6).map { x.lowerBound - $0 } + (0..<6).map { x.upperBound + $0 }
        let columns = sides.filter { (0..<view.width).contains($0) }
        var each: [Int: [[UInt8]]] = [:]
        var all: [[UInt8]] = []
        for y in rows {
            let samples = columns.map { pixel($0, y) }
            each[y] = samples
            all += samples
        }
        if all.isEmpty, !rows.isEmpty {
            let row = rows.lowerBound > 0 ? rows.lowerBound - 1 : min(rows.upperBound, view.height - 1)
            all = stride(from: 0, to: view.width, by: max(1, view.width / 32)).map { pixel($0, row) }
        }
        let overall = mode(all).value
        var fills: [Int: [UInt8]] = [:]
        for y in rows {
            let samples = each[y] ?? []
            let (value, count) = mode(samples)
            fills[y] = !samples.isEmpty && count * 10 >= samples.count * 6 ? value : overall
        }
        return fills
    }

    /// The most common of some colours, and how many times it comes; the
    /// first found wins a tie.
    static func mode(_ colours: [[UInt8]]) -> (value: [UInt8], count: Int) {
        var counts: [[UInt8]: Int] = [:]
        var best: (value: [UInt8], count: Int) = ([0, 0, 0, 255], 0)
        for colour in colours {
            let count = (counts[colour] ?? 0) + 1
            counts[colour] = count
            if count > best.count { best = (colour, count) }
        }
        return best
    }
}
