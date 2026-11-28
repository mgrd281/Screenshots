import XCTest
@testable import Tendedero

/// What stays put while a page scrolls, on pages made up here: a card that
/// sticks beside lines that move, one right under the toolbar, one that lets
/// go at the end of its column, one with a highlighted line that changes, a
/// chat button and a bar at the window's foot, and what must never be
/// painted: a rule down the page, a column's edge, a pattern that repeats
/// as far as the page moved. The card shows once, where it first was;
/// nothing that moves with the page is touched.
final class StuckPartsTests: XCTestCase {
    private let width = 160, height = 120
    private let background: [UInt8] = [200, 200, 200, 255]
    /// The card's side column, and the lines' column.
    private let card = 8..<48, lines = 64..<152

    /// A page of lines in a column, with blank space between them.
    private func page(_ x: Int, _ y: Int) -> [UInt8] {
        guard lines.contains(x), (y / 12) % 2 == 0 else { return background }
        let value = UInt8(truncatingIfNeeded: (x &* 37 &+ y &* 91) % 180)
        return [value, value / 2, 255 - value, 255]
    }

    /// The card: white, with dark marks on it that never repeat, as the
    /// words of a filter box read; its highlighted line, if any, blue.
    private func cardPixel(_ x: Int, _ y: Int, highlight: Int? = nil) -> [UInt8] {
        if let highlight, (highlight..<(highlight + 8)).contains(y) {
            return (x + y) % 4 == 0 ? [255, 255, 255, 255] : [20, 90, 220, 255]
        }
        var h = UInt64(truncatingIfNeeded: x &* 73_856_093 ^ y &* 19_349_663)
        h ^= h >> 29
        h = h &* 0xbf58476d1ce4e5b9
        h ^= h >> 32
        return h % 3 == 0 ? [30, 30, 30, 255] : [255, 255, 255, 255]
    }

    /// The window `offset` rows down the page, with the card 50 rows tall at
    /// `cardTop` in the window, and anything else drawn over it.
    private func view(offset: Int, cardTop: Int?, highlight: Int? = nil,
                      over: ((Int, Int) -> [UInt8]?)? = nil) -> StuckPixels {
        var bytes: [UInt8] = []
        bytes.reserveCapacity(width * height * 4)
        for y in 0..<height {
            for x in 0..<width {
                if let made = over?(x, y) {
                    bytes += made
                } else if let top = cardTop, card.contains(x), (top..<(top + 50)).contains(y) {
                    bytes += cardPixel(x - card.lowerBound, y - top, highlight: highlight)
                } else {
                    bytes += page(x, y + offset)
                }
            }
        }
        return StuckPixels(width: width, height: height, bytesPerRow: width * 4, bytes: bytes)
    }

    private func pixel(_ pixels: StuckPixels, _ x: Int, _ y: Int) -> [UInt8] {
        let i = y * pixels.bytesPerRow + x * 4
        return Array(pixels.bytes[i..<(i + 4)])
    }

    private func around(_ before: StuckPixels?, _ after: StuckPixels?, shift: Int = 50) -> [StuckParts.Neighbour] {
        (before.map { [StuckParts.Neighbour(pixels: $0, shift: shift, later: false)] } ?? [])
            + (after.map { [StuckParts.Neighbour(pixels: $0, shift: shift, later: true)] } ?? [])
    }

    /// The card starts at row 30 of the page and sticks 10 rows below the
    /// window's top: in the first view it is where it is on the page; once
    /// the page moved 50 rows, it stays at 10.
    func testACardThatSticksShowsOnceAndTheLinesStay() {
        let first = view(offset: 0, cardTop: 30)
        var second = view(offset: 50, cardTop: 10)
        let third = view(offset: 100, cardTop: 10)
        let before = second
        let strip = 40..<height
        XCTAssertTrue(StuckParts.clean(&second, beside: around(first, third), rows: strip).painted)
        // Where the card was stuck, in the rows the view adds: the colour beside it.
        for y in strip where y < 60 {
            for x in card { XCTAssertEqual(pixel(second, x, y), background, "card left at \(x), \(y)") }
        }
        // The lines that moved, untouched, and so is everything above the strip.
        for y in 0..<height {
            for x in lines { XCTAssertEqual(pixel(second, x, y), pixel(before, x, y), "line changed at \(x), \(y)") }
        }
        for y in 0..<strip.lowerBound {
            for x in 0..<width { XCTAssertEqual(pixel(second, x, y), pixel(before, x, y)) }
        }
    }

    /// The first view the card sticks in: it came from lower down, so only
    /// the view after shows it stayed put.
    func testTheFirstViewItSticksInIsCleanedByTheNext() {
        let first = view(offset: 0, cardTop: 30)
        var second = view(offset: 50, cardTop: 10)
        let third = view(offset: 100, cardTop: 10)
        XCTAssertFalse(StuckParts.clean(&second, beside: around(first, nil), rows: 40..<height).painted)
        XCTAssertTrue(StuckParts.clean(&second, beside: around(nil, third), rows: 40..<height).painted)
        XCTAssertEqual(pixel(second, 20, 50), background)
    }

    /// A card that sticks right under the browser's toolbar is a part of its
    /// own, once the toolbar is known: it is painted, the toolbar is not.
    func testACardRightUnderTheToolbarIsStillFound() {
        let toolbar: (Int, Int) -> [UInt8]? = { x, y in
            y < 16 ? ((x / 5 + y) % 3 == 0 ? [90, 90, 90, 255] : [236, 236, 236, 255]) : nil
        }
        let first = view(offset: 0, cardTop: 40, over: toolbar)
        var second = view(offset: 50, cardTop: 17, over: toolbar)
        let third = view(offset: 100, cardTop: 17, over: toolbar)
        let cleaned = StuckParts.clean(&second, beside: around(first, third), rows: 40..<height, bars: (top: 16, bottom: 0))
        XCTAssertTrue(cleaned.painted)
        XCTAssertEqual(pixel(second, 20, 60), background)
        XCTAssertFalse(cleaned.parts.contains { $0.y.lowerBound < 8 }, "the toolbar is no part")
    }

    /// The card lets go at the end of its column: in the view after the last
    /// one it stuck in, it sits a little higher, moving with the page. Found
    /// from the part kept when that view was cleaned, it is painted there too.
    func testACardThatLetsGoAtTheEndOfItsColumnIsFollowed() {
        let before = view(offset: 50, cardTop: 10)
        let stuck = view(offset: 100, cardTop: 10)
        let gone = view(offset: 150, cardTop: 0)
        // Each view is compared as it was taken, not as it was painted.
        var cleaned = stuck
        let held = StuckParts.clean(&cleaned, beside: around(before, gone), rows: 40..<height).parts
        XCTAssertFalse(held.isEmpty)
        var last = gone
        let after = view(offset: 200, cardTop: -50)
        XCTAssertTrue(StuckParts.clean(&last, beside: around(stuck, after), rows: 40..<height, held: held).painted)
        for y in 40..<50 {
            for x in card { XCTAssertEqual(pixel(last, x, y), background, "card left at \(x), \(y)") }
        }
        XCTAssertEqual(pixel(last, 100, 45), pixel(gone, 100, 45))
    }

    /// A list that sticks, with the line for the part of the page in view
    /// highlighted: that line changes from view to view, and goes with it.
    func testAHighlightedLineThatChangesGoesWithTheCard() {
        let before = view(offset: 50, cardTop: 10, highlight: 0)
        var now = view(offset: 100, cardTop: 10, highlight: 16)
        let after = view(offset: 150, cardTop: 10, highlight: 32)
        XCTAssertTrue(StuckParts.clean(&now, beside: around(before, after), rows: 0..<height).painted)
        for y in 26..<34 {
            for x in card { XCTAssertEqual(pixel(now, x, y), background, "highlight left at \(x), \(y)") }
        }
    }

    /// A chat button, and a bar, at the window's foot stay in the last
    /// view, where they show once, when the foot is kept.
    func testWhatSitsAtTheFootStaysWhenTheFootIsKept() {
        let button: (Int, Int) -> [UInt8]? = { x, y in
            (100..<150).contains(x) && (90..<118).contains(y) ? ((x + y) % 3 == 0 ? [0, 90, 200, 255] : [255, 255, 255, 255]) : nil
        }
        let before = view(offset: 50, cardTop: nil, over: button)
        var last = view(offset: 100, cardTop: nil, over: button)
        let kept = last
        XCTAssertFalse(StuckParts.clean(&last, beside: around(before, nil), rows: 0..<height, foot: 32).painted)
        XCTAssertEqual(last, kept)
        // Kept nowhere else: elsewhere it shows again at every seam.
        XCTAssertTrue(StuckParts.clean(&last, beside: around(before, nil), rows: 0..<height, foot: 0).painted)
        XCTAssertEqual(pixel(last, 120, 104), background)

        // A bar taller than the foot, still sitting on it.
        let bar: (Int, Int) -> [UInt8]? = { x, y in
            (70..<120).contains(y) && (8..<150).contains(x) ? ((x * 7 + y) % 5 == 0 ? [0, 0, 0, 255] : [250, 240, 200, 255]) : nil
        }
        var foot = view(offset: 100, cardTop: nil, over: bar)
        let shown = foot
        XCTAssertFalse(StuckParts.clean(&foot, beside: around(view(offset: 50, cardTop: nil, over: bar), nil),
                                        rows: 0..<height, foot: 32).painted)
        XCTAssertEqual(foot, shown)
    }

    /// A rule down the page, and the edge of a white column on a gray page,
    /// are where they were in the view before, yet move with the page:
    /// nothing is painted, also in rows where the move cannot be checked.
    func testARuleAndAColumnsEdgeAreLeftAlone() {
        let column: (Int, Int) -> [UInt8]? = { x, y in
            if x == 101 { return [80, 80, 80, 255] }
            if (20..<60).contains(x) { return [255, 255, 255, 255] }
            return nil
        }
        let first = view(offset: 0, cardTop: nil, over: column)
        var second = view(offset: 50, cardTop: nil, over: column)
        let third = view(offset: 100, cardTop: nil, over: column)
        let kept = second
        XCTAssertFalse(StuckParts.clean(&second, beside: around(first, third), rows: 0..<height).painted)
        XCTAssertEqual(second, kept)

        // Under a toolbar too, where a move that lands in it tells nothing.
        let withToolbar: (Int, Int) -> [UInt8]? = { x, y in
            y < 16 ? ((x / 5 + y) % 3 == 0 ? [90, 90, 90, 255] : [236, 236, 236, 255]) : column(x, y)
        }
        let above = view(offset: 0, cardTop: nil, over: withToolbar)
        var middle = view(offset: 50, cardTop: nil, over: withToolbar)
        let below = view(offset: 100, cardTop: nil, over: withToolbar)
        let shown = middle
        XCTAssertFalse(StuckParts.clean(&middle, beside: around(above, below), rows: 16..<height,
                                        bars: (top: 16, bottom: 0)).painted)
        XCTAssertEqual(middle, shown)
    }

    /// Lines that repeat as far as the page moved look the same where they
    /// were, yet they moved: nothing is painted.
    func testAPatternThatRepeatsWithTheMoveIsLeftAlone() {
        func striped(_ offset: Int) -> StuckPixels {
            view(offset: offset, cardTop: nil) { x, y in
                ((y + offset) % 25) < 5 && (64..<112).contains(x) ? [20, 20, 20, 255] : self.background
            }
        }
        var later = striped(50)
        XCTAssertFalse(StuckParts.clean(&later, beside: around(striped(0), striped(100)), rows: 0..<height).painted)
    }

    /// Without a move, or beside a view of another size, nothing is told.
    func testNothingIsPaintedWithoutAMove() {
        let still = view(offset: 0, cardTop: 10)
        var same = still
        XCTAssertFalse(StuckParts.clean(&same, beside: [.init(pixels: still, shift: 0, later: true)], rows: 0..<height).painted)
        let small = StuckPixels(width: 10, height: 10, bytesPerRow: 40, bytes: [UInt8](repeating: 0, count: 400))
        XCTAssertFalse(StuckParts.clean(&same, beside: [.init(pixels: small, shift: 50, later: true)], rows: 0..<height).painted)
        XCTAssertEqual(same, still)
    }
}
