import XCTest
@testable import Tendedero

/// What stays put while a page scrolls, on pages made up here: a card that
/// sticks beside lines that move, a chat button at the window's foot, a
/// pattern that repeats as far as the page moved. The card shows once, where
/// it first was; nothing that moves is touched.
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
    /// words of a filter box read.
    private func cardPixel(_ x: Int, _ y: Int) -> [UInt8] {
        var h = UInt64(truncatingIfNeeded: x &* 73_856_093 ^ y &* 19_349_663)
        h ^= h >> 29
        h = h &* 0xbf58476d1ce4e5b9
        h ^= h >> 32
        return h % 3 == 0 ? [30, 30, 30, 255] : [255, 255, 255, 255]
    }

    /// The window `offset` rows down the page, with the card 50 rows tall at
    /// `cardTop` in the window, and anything else drawn over it.
    private func view(offset: Int, cardTop: Int?, over: ((Int, Int) -> [UInt8]?)? = nil) -> StuckPixels {
        var bytes: [UInt8] = []
        bytes.reserveCapacity(width * height * 4)
        for y in 0..<height {
            for x in 0..<width {
                if let made = over?(x, y) {
                    bytes += made
                } else if let top = cardTop, card.contains(x), (top..<(top + 50)).contains(y) {
                    bytes += cardPixel(x - card.lowerBound, y - top)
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

    /// The card starts at row 30 of the page and sticks 10 rows below the
    /// window's top: in the first view it is where it is on the page; once
    /// the page moved 50 rows, it stays at 10.
    func testACardThatSticksShowsOnceAndTheLinesStay() {
        let first = view(offset: 0, cardTop: 30)
        var second = view(offset: 50, cardTop: 10)
        let third = view(offset: 100, cardTop: 10)
        let before = second
        let strip = 40..<height
        let painted = StuckParts.clean(&second, beside: [
            .init(pixels: first, shift: 50, later: false),
            .init(pixels: third, shift: 50, later: true),
        ], rows: strip)
        XCTAssertTrue(painted)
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
        XCTAssertFalse(StuckParts.clean(&second, beside: [.init(pixels: first, shift: 50, later: false)], rows: 40..<height))
        XCTAssertTrue(StuckParts.clean(&second, beside: [.init(pixels: third, shift: 50, later: true)], rows: 40..<height))
        XCTAssertEqual(pixel(second, 20, 50), background)
    }

    /// A chat button at the window's foot stays in the last view, where it
    /// shows once, when the foot is kept.
    func testAButtonAtTheFootStaysWhenTheFootIsKept() {
        let button: (Int, Int) -> [UInt8]? = { x, y in
            (100..<150).contains(x) && (90..<118).contains(y) ? ((x + y) % 3 == 0 ? [0, 90, 200, 255] : [255, 255, 255, 255]) : nil
        }
        let before = view(offset: 50, cardTop: nil, over: button)
        var last = view(offset: 100, cardTop: nil, over: button)
        let kept = last
        XCTAssertFalse(StuckParts.clean(&last, beside: [.init(pixels: before, shift: 50, later: false)],
                                        rows: 0..<height, foot: 32))
        XCTAssertEqual(last, kept)
        // Kept nowhere else: elsewhere it shows again at every seam.
        XCTAssertTrue(StuckParts.clean(&last, beside: [.init(pixels: before, shift: 50, later: false)],
                                       rows: 0..<height, foot: 0))
        XCTAssertEqual(pixel(last, 120, 104), background)
    }

    /// Lines that repeat as far as the page moved look the same where they
    /// were, yet they moved: nothing is painted.
    func testAPatternThatRepeatsWithTheMoveIsLeftAlone() {
        func striped(_ offset: Int) -> StuckPixels {
            view(offset: offset, cardTop: nil) { x, y in
                ((y + offset) % 25) < 5 && self.lines.contains(x) ? [20, 20, 20, 255] : self.background
            }
        }
        var later = striped(50)
        XCTAssertFalse(StuckParts.clean(&later, beside: [.init(pixels: striped(0), shift: 50, later: false)],
                                        rows: 0..<height))
    }

    /// Without a move, or beside a view of another size, nothing is told.
    func testNothingIsPaintedWithoutAMove() {
        let still = view(offset: 0, cardTop: 10)
        var same = still
        XCTAssertFalse(StuckParts.clean(&same, beside: [.init(pixels: still, shift: 0, later: true)], rows: 0..<height))
        let small = StuckPixels(width: 10, height: 10, bytesPerRow: 40, bytes: [UInt8](repeating: 0, count: 400))
        XCTAssertFalse(StuckParts.clean(&same, beside: [.init(pixels: small, shift: 50, later: true)], rows: 0..<height))
        XCTAssertEqual(same, still)
    }
}
