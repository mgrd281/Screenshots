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
/// with the one before or after it, the page moved between them, and is
/// painted over in the later views with the colour beside it, so it shows
/// once, where it first was.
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
    /// How many blocks apart two stuck blocks may be and still belong to
    /// one part, like the lines of one card.
    static let reach = 5
    /// The fewest stuck blocks that make a part: fewer is a caret, or two
    /// views that happen to agree.
    static let least = 6

    /// A yes or no for each block of a view, row by row.
    struct Grid: Equatable {
        let columns: Int
        let rows: Int
        var cells: [Bool]

        init(columns: Int, rows: Int) {
            self.columns = columns
            self.rows = rows
            cells = [Bool](repeating: false, count: columns * rows)
        }

        subscript(column: Int, row: Int) -> Bool {
            get { cells[row * columns + column] }
            set { cells[row * columns + column] = newValue }
        }
    }

    /// A part to paint over: the blocks it covers, as pixels, and the
    /// blocks that stayed where they were there, which are painted.
    struct Part: Equatable {
        var x: Range<Int>
        var y: Range<Int>
        var blocks: [(column: Int, row: Int)]

        static func == (a: Part, b: Part) -> Bool {
            a.x == b.x && a.y == b.y && a.blocks.elementsEqual(b.blocks) { $0 == $1 }
        }
    }

    /// Paints over, in `rows` of `view`, what stayed where it was in a
    /// neighbour while the page moved, like a column that sticks, with the
    /// colour beside it. What sits wholly in the lowest `foot` rows stays,
    /// like a chat button at the window's foot. True when anything was
    /// painted.
    static func clean(_ view: inout StuckPixels, beside neighbours: [Neighbour], rows: Range<Int>,
                      foot: Int = 0) -> Bool {
        let rows = rows.clamped(to: 0..<max(0, view.height))
        guard !rows.isEmpty, fits(view) else { return false }
        // Every part and the colour beside it are found before any is
        // painted, so each is read from the view as it was taken.
        var found: [(part: Part, fills: [Int: [UInt8]])] = []
        for neighbour in neighbours where fits(neighbour.pixels) {
            let (still, stuck) = blocks(view, neighbour)
            for part in parts(stuck, still: still, in: view, foot: foot) where part.y.overlaps(rows) {
                var fills: [Int: [UInt8]] = [:]
                for y in part.y.clamped(to: rows) { fills[y] = colour(beside: part, at: y, in: view) }
                found.append((part, fills))
            }
        }
        for (part, fills) in found { paint(part, in: &view, fills: fills) }
        return !found.isEmpty
    }

    /// Whether a view's bytes hold its rows.
    static func fits(_ pixels: StuckPixels) -> Bool {
        pixels.width > 0 && pixels.height > 0 && pixels.bytesPerRow >= pixels.width * 4
            && pixels.bytes.count >= pixels.bytesPerRow * (pixels.height - 1) + pixels.width * 4
    }

    /// For each block of `view`: whether it is where it was in the
    /// neighbour (`still`), and whether it is also something that stays put
    /// there (`stuck`): something on it, and not where the page's move
    /// would have brought it, as a plain stretch or a pattern that repeats
    /// would be.
    static func blocks(_ view: StuckPixels, _ other: Neighbour) -> (still: Grid, stuck: Grid) {
        let columns = (view.width + block - 1) / block, rows = (view.height + block - 1) / block
        var still = Grid(columns: columns, rows: rows), stuck = Grid(columns: columns, rows: rows)
        let o = other.pixels
        guard o.width == view.width, o.height == view.height, other.shift > 0 else { return (still, stuck) }
        // Where the page's move takes a row of this view in the other.
        let delta = other.later ? -other.shift : other.shift
        view.bytes.withUnsafeBufferPointer { v in
            o.bytes.withUnsafeBufferPointer { n in
                func same(_ i: Int, _ j: Int) -> Bool {
                    abs(Int(v[i]) - Int(n[j])) <= tolerance && abs(Int(v[i + 1]) - Int(n[j + 1])) <= tolerance
                        && abs(Int(v[i + 2]) - Int(n[j + 2])) <= tolerance
                }
                for row in 0..<rows {
                    let ys = (row * block)..<min(row * block + block, view.height)
                    for column in 0..<columns {
                        let xs = (column * block)..<min(column * block + block, view.width)
                        // Where it was.
                        var isStill = true
                        check: for y in ys {
                            for x in xs {
                                let i = y * view.bytesPerRow + x * 4
                                if !same(i, y * o.bytesPerRow + x * 4) {
                                    isStill = false
                                    break check
                                }
                            }
                        }
                        guard isStill else { continue }
                        still[column, row] = true
                        // Something on it.
                        var low = Int.max, high = Int.min
                        for y in ys {
                            for x in xs {
                                let i = y * view.bytesPerRow + x * 4
                                let luma = (Int(v[i]) * 2 + Int(v[i + 1]) * 5 + Int(v[i + 2])) / 8
                                low = min(low, luma)
                                high = max(high, luma)
                            }
                        }
                        guard high - low > 12 else { continue }
                        // Not where the move would have brought it.
                        var follows = ys.lowerBound + delta >= 0 && ys.upperBound + delta <= view.height
                        if follows {
                            moved: for y in ys {
                                for x in xs where !same(y * view.bytesPerRow + x * 4, (y + delta) * o.bytesPerRow + x * 4) {
                                    follows = false
                                    break moved
                                }
                            }
                        }
                        stuck[column, row] = !follows
                    }
                }
            }
        }
        return (still, stuck)
    }

    /// The parts that stayed put: stuck blocks near enough to each other
    /// to be one thing, like the lines and the edge of one card, many
    /// enough not to be chance. Each covers its stuck blocks and those
    /// between them, and one more block round them for its edge and shadow;
    /// of these, the ones that were where they were are painted. Left out:
    /// a part wholly in the lowest `foot` rows, like a chat button at the
    /// window's foot, and one most of the window wide and tall, like a
    /// background that stays as the page moves over it.
    static func parts(_ stuck: Grid, still: Grid, in view: StuckPixels, foot: Int = 0) -> [Part] {
        var seen = [Bool](repeating: false, count: stuck.cells.count)
        var parts: [Part] = []
        for start in stuck.cells.indices where stuck.cells[start] && !seen[start] {
            // Every stuck block within reach of one already found.
            var members: [Int] = []
            var queue = [start]
            seen[start] = true
            while let cell = queue.popLast() {
                members.append(cell)
                let column = cell % stuck.columns, row = cell / stuck.columns
                for r in max(0, row - reach)...min(stuck.rows - 1, row + reach) {
                    for c in max(0, column - reach)...min(stuck.columns - 1, column + reach) {
                        let other = r * stuck.columns + c
                        if stuck.cells[other], !seen[other] {
                            seen[other] = true
                            queue.append(other)
                        }
                    }
                }
            }
            guard members.count >= least else { continue }
            let columns = members.map { $0 % stuck.columns }, rows = members.map { $0 / stuck.columns }
            let left = max(0, columns.min()! - 1), right = min(stuck.columns - 1, columns.max()! + 1)
            let top = max(0, rows.min()! - 1), bottom = min(stuck.rows - 1, rows.max()! + 1)
            let x = (left * block)..<min((right + 1) * block, view.width)
            let y = (top * block)..<min((bottom + 1) * block, view.height)
            if foot > 0, rows.min()! * block >= view.height - foot { continue }
            if x.count * 10 > view.width * 6, y.count * 10 > view.height * 4 { continue }
            var blocks: [(column: Int, row: Int)] = []
            for r in top...bottom {
                for c in left...right where still[c, r] { blocks.append((c, r)) }
            }
            parts.append(Part(x: x, y: y, blocks: blocks))
        }
        return parts
    }

    /// Paints a part's blocks with the colour beside the part in each row,
    /// as the page shows there when nothing sticks: in the rows `fills`
    /// has, and no others.
    static func paint(_ part: Part, in view: inout StuckPixels, fills: [Int: [UInt8]]) {
        let width = view.width, height = view.height, perRow = view.bytesPerRow
        view.bytes.withUnsafeMutableBufferPointer { bytes in
            for (column, row) in part.blocks {
                let ys = (row * block)..<min(row * block + block, height)
                let xs = (column * block)..<min(column * block + block, width)
                for y in ys {
                    guard let colour = fills[y] else { continue }
                    for x in xs {
                        let i = y * perRow + x * 4
                        bytes[i] = colour[0]
                        bytes[i + 1] = colour[1]
                        bytes[i + 2] = colour[2]
                        bytes[i + 3] = colour[3]
                    }
                }
            }
        }
    }

    /// The colour beside a part in one row: the one most of the few pixels
    /// just left and right of it have, or, for a part the window's whole
    /// width, the one most of the row just above or below it has.
    static func colour(beside part: Part, at y: Int, in view: StuckPixels) -> [UInt8] {
        func pixel(_ x: Int, _ y: Int) -> [UInt8] {
            let i = y * view.bytesPerRow + x * 4
            return Array(view.bytes[i..<(i + 4)])
        }
        var samples: [[UInt8]] = []
        for x in [part.x.lowerBound - 1, part.x.lowerBound - 2, part.x.lowerBound - 3,
                  part.x.upperBound, part.x.upperBound + 1, part.x.upperBound + 2] where (0..<view.width).contains(x) {
            samples.append(pixel(x, y))
        }
        if samples.isEmpty {
            let row = part.y.lowerBound > 0 ? part.y.lowerBound - 1 : min(part.y.upperBound, view.height - 1)
            samples = stride(from: 0, to: view.width, by: max(1, view.width / 32)).map { pixel($0, row) }
        }
        // The most common, the first found winning a tie.
        var best = samples[0], most = 0
        for candidate in samples {
            let count = samples.filter { $0 == candidate }.count
            if count > most {
                best = candidate
                most = count
            }
        }
        return best
    }
}
