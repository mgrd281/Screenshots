import CoreGraphics
import Foundation

/// Which window a screenshot shows, so its time stamp names the page of the
/// browser that is in the picture, and only that one. Worked out from the
/// windows on screen as the window server lists them: front to back, in
/// points counted from the top left of the main screen.
enum StampSource {
    /// One window on screen.
    struct Window: Equatable, Sendable {
        /// The window server's number for it.
        var number: Int
        /// The process it belongs to.
        var owner: Int32
        /// 0 for an app's ordinary windows; menus, the Dock and panels
        /// floating above them have higher ones.
        var layer: Int
        var bounds: CGRect
        var alpha: Double
    }

    /// The window a picture of `area` shows: the one that is the area
    /// itself, as a window taken with a click is, even where another covers
    /// part of it; otherwise the frontmost one under the area's middle. Only
    /// windows that can be seen count, and never those of the processes
    /// `skipped`: Snapfly's own, which it leaves out of what it captures,
    /// and the Screenshot app's thumbnail.
    static func window(showing area: CGRect, in windows: [Window], leaving skipped: Set<Int32>) -> Window? {
        let seen = windows.filter { isOrdinary($0) && !skipped.contains($0.owner) }
        if let exact = seen.first(where: { matches($0.bounds, area) }) { return exact }
        let middle = CGPoint(x: area.midX, y: area.midY)
        return seen.first { $0.bounds.contains(middle) }
    }

    /// Whether a window is its app's front window, the one an app means when
    /// asked for its front window's page: the first of its main windows in
    /// the list, which runs front to back.
    static func isFront(_ window: Window, in windows: [Window]) -> Bool {
        frontWindow(of: window.owner, in: windows) == window
    }

    /// An app's front window, the first of its main windows in the list.
    static func frontWindow(of owner: Int32, in windows: [Window]) -> Window? {
        windows.first { isMain($0) && $0.owner == owner }
    }

    /// Whether an app's front window is on screen, and on the screen taken
    /// when that is known, so a whole screen names only a page it can show.
    static func showsFrontWindow(of owner: Int32, in windows: [Window], within screen: CGRect? = nil) -> Bool {
        guard let front = frontWindow(of: owner, in: windows) else { return false }
        return screen.map { $0.intersects(front.bounds) } ?? true
    }

    /// Turns a place counted from the bottom left of the main screen, as
    /// AppKit counts, into one counted from the top left, as the window
    /// server counts.
    static func fromTop(_ rect: CGRect, mainHeight: CGFloat) -> CGRect {
        CGRect(x: rect.minX, y: mainHeight - rect.maxY, width: rect.width, height: rect.height)
    }

    /// An app's own window that can be seen, not a sliver of one.
    private static func isOrdinary(_ window: Window) -> Bool {
        window.layer == 0 && window.alpha > 0 && window.bounds.width > 40 && window.bounds.height > 40
    }

    /// A window large enough to be one a page is shown in, rather than a
    /// browser's small helper windows.
    private static func isMain(_ window: Window) -> Bool {
        isOrdinary(window) && window.bounds.width > 100 && window.bounds.height > 100
    }

    /// Two places that are the same, give or take a couple of points.
    private static func matches(_ a: CGRect, _ b: CGRect) -> Bool {
        abs(a.minX - b.minX) <= 2 && abs(a.minY - b.minY) <= 2
            && abs(a.width - b.width) <= 2 && abs(a.height - b.height) <= 2
    }
}
