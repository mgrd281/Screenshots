import XCTest
@testable import Tendedero

/// Which window a screenshot shows, so its time stamp names that browser's
/// page, and no other app's.
final class StampSourceTests: XCTestCase {
    private let me: Int32 = 1
    private let browser: Int32 = 2
    private let chat: Int32 = 3

    private func window(_ number: Int, _ owner: Int32, _ bounds: CGRect, layer: Int = 0,
                        alpha: Double = 1) -> StampSource.Window {
        StampSource.Window(number: number, owner: owner, layer: layer, bounds: bounds, alpha: alpha)
    }

    func testTheWindowUnderTheMiddleOfTheArea() {
        let front = window(1, chat, CGRect(x: 0, y: 0, width: 600, height: 400))
        let behind = window(2, browser, CGRect(x: 0, y: 0, width: 1400, height: 900))
        let windows = [front, behind]
        XCTAssertEqual(StampSource.window(showing: CGRect(x: 100, y: 100, width: 200, height: 100), in: windows,
                                          leaving: [me]), front)
        XCTAssertEqual(StampSource.window(showing: CGRect(x: 800, y: 500, width: 200, height: 100), in: windows,
                                          leaving: [me]), behind)
        // Over the desktop: no window, so no page.
        XCTAssertNil(StampSource.window(showing: CGRect(x: 1500, y: 950, width: 50, height: 50), in: windows,
                                        leaving: [me]))
    }

    func testAWindowTakenWholeIsThatWindowEvenWhereAnotherCoversIt() {
        let cover = window(1, chat, CGRect(x: 300, y: 200, width: 600, height: 400))
        let page = window(2, browser, CGRect(x: 100, y: 100, width: 1000, height: 700))
        XCTAssertEqual(StampSource.window(showing: CGRect(x: 101, y: 99, width: 1000, height: 701), in: [cover, page],
                                          leaving: [me]), page)
    }

    func testSnapflysOwnSeeThroughFloatingAndTinyWindowsAreLeftOut() {
        let middle = CGRect(x: 400, y: 300, width: 10, height: 10)
        let line = window(1, me, CGRect(x: 0, y: 0, width: 1000, height: 800))
        let clear = window(2, chat, CGRect(x: 0, y: 0, width: 1000, height: 800), alpha: 0)
        let panel = window(3, chat, CGRect(x: 0, y: 0, width: 1000, height: 800), layer: 3)
        let sliver = window(4, chat, CGRect(x: 380, y: 290, width: 40, height: 40))
        let page = window(5, browser, CGRect(x: 0, y: 0, width: 1000, height: 800))
        XCTAssertEqual(StampSource.window(showing: middle, in: [line, clear, panel, sliver, page], leaving: [me]), page)
    }

    /// The Screenshot app's pictures show Snapfly's windows: one over the
    /// browser is what such a picture shows, so it names no page.
    func testSnapflysWindowCountsWhereThePictureShowsIt() {
        let settings = window(1, me, CGRect(x: 200, y: 150, width: 700, height: 500))
        let page = window(2, browser, CGRect(x: 0, y: 0, width: 1400, height: 900))
        let area = CGRect(x: 300, y: 250, width: 300, height: 200)
        XCTAssertEqual(StampSource.window(showing: area, in: [settings, page], leaving: []), settings)
        XCTAssertEqual(StampSource.window(showing: area, in: [settings, page], leaving: [me]), page)
    }

    func testOnlyTheBrowsersFrontWindowSaysItsPage() {
        let helper = window(1, browser, CGRect(x: 0, y: 0, width: 90, height: 60))
        let first = window(2, browser, CGRect(x: 0, y: 0, width: 800, height: 900))
        let second = window(3, browser, CGRect(x: 820, y: 0, width: 800, height: 900))
        let list = [helper, first, second]
        XCTAssertTrue(StampSource.isFront(first, in: list))
        XCTAssertFalse(StampSource.isFront(second, in: list))
    }

    func testAnAppWithAWindowOnScreen() {
        let list = [window(1, browser, CGRect(x: 0, y: 0, width: 800, height: 600)),
                    window(2, chat, CGRect(x: 0, y: 0, width: 60, height: 60))]
        XCTAssertTrue(StampSource.showsFrontWindow(of: browser, in: list))
        XCTAssertFalse(StampSource.showsFrontWindow(of: chat, in: list))
        XCTAssertFalse(StampSource.showsFrontWindow(of: me, in: list))
    }

    /// With two screens, each taken whole, only the screen the browser's
    /// front window is on names its page.
    func testAWholeScreenNamesOnlyAPageOnIt() {
        let main = CGRect(x: 0, y: 0, width: 1512, height: 982)
        let other = CGRect(x: 1512, y: 0, width: 1920, height: 1080)
        let list = [window(1, browser, CGRect(x: 1600, y: 40, width: 1200, height: 900))]
        XCTAssertTrue(StampSource.showsFrontWindow(of: browser, in: list, within: other))
        XCTAssertFalse(StampSource.showsFrontWindow(of: browser, in: list, within: main))
    }

    func testCountedFromTheTop() {
        // A main screen 982 points tall: an area 100 points above its foot.
        XCTAssertEqual(StampSource.fromTop(CGRect(x: 10, y: 100, width: 300, height: 200), mainHeight: 982),
                       CGRect(x: 10, y: 682, width: 300, height: 200))
    }
}
