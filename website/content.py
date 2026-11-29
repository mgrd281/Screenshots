# The words on the Snapfly website, in English, German and Arabic.
# Labels the app itself shows (menu items, settings, line styles) are not
# here: build.py reads them from the app's Localizable.strings, so the site
# always says what the app says.

import os

# Where the site lives. GitHub Pages is the default; a host with its own
# domain (Vercel) sets SNAPFLY_SITE_URL to that address, ending in a slash.
SITE_URL = os.environ.get("SNAPFLY_SITE_URL") or "https://mgrd281.github.io/Screenshots/"
DOWNLOAD = "https://github.com/mgrd281/Screenshots/releases/download/latest/Snapfly.zip"
REPO = "https://github.com/mgrd281/Screenshots"
EMAIL = "mgrdegh@gmx.de"
MAKER = "Mgrdegh Ghazarian"
# The day the privacy policy last changed. It is the same policy in every
# language, so one date; each language writes it out as "updated".
PRIVACY_UPDATED = "2026-11-28"
# The day the terms and the withdrawal page last changed, written out in
# each language as "legal_updated".
LEGAL_UPDATED = "2026-11-28"

# Apple's own pages for Snapfly Pro, which Apple sells: where a purchase is
# withdrawn from, where a subscription is cancelled, and the licence an app
# from the App Store comes under. The apps' Pro screen opens the first two.
APPLE_WITHDRAWAL = "https://reportaproblem.apple.com/"
APPLE_SUBSCRIPTIONS = "https://apps.apple.com/account/subscriptions"
APPLE_EULA = "https://www.apple.com/legal/internet-services/itunes/dev/stdeula/"
# Apple's Media Services Terms: the German edition for German, the Irish one,
# in English, for the rest of the European Union.
APPLE_TERMS_DE = "https://www.apple.com/legal/internet-services/itunes/de/terms.html"
APPLE_TERMS_EU = "https://www.apple.com/legal/internet-services/itunes/ie/terms.html"
# Where Apple Distribution International takes a withdrawal by letter or email.
APPLE_ADI = ["Apple Distribution International Ltd.", "Apple Support", "Hollyhill Industrial Estate, Hollyhill",
             "Cork, Republic of Ireland"]
APPLE_ADI_EMAIL = "rightofwithdrawal@apple.com"
# The address as it is set on the page, a line at a time, and on one line,
# as the model form begins.
ADI_LINES = "<br>".join(APPLE_ADI + [f'<a href="mailto:{APPLE_ADI_EMAIL}">{APPLE_ADI_EMAIL}</a>'])
ADI_LINES_AR = "<br>".join([f"<bdi>{line}</bdi>" for line in APPLE_ADI]
                           + [f'<a href="mailto:{APPLE_ADI_EMAIL}"><bdi>{APPLE_ADI_EMAIL}</bdi></a>'])
ADI_ONE_LINE = ", ".join(APPLE_ADI + [APPLE_ADI_EMAIL])

# Code, folder, name in the language menu.
LANGS = [("en", "", "English"), ("de", "de/", "Deutsch"), ("ar", "ar/", "العربية")]

# The airmail label, in every language at once, as real airmail labels are:
# the page's own language large, the others under it. French is the Universal
# Postal Union's own.
AIRMAIL = {"en": "By Air Mail", "de": "Luftpost", "ar": "بالبريد الجوي", "fr": "Par Avion"}

TEXT = {}

TEXT["en"] = dict(
    dir="ltr",
    title_home="Snapfly: screenshots, one click from any chat",
    desc_home="Snapfly hangs every screenshot on a line at the top of your Mac's screen, ready to copy or send into any chat, with private details covered. Free for macOS 14 or later.",
    title_privacy="Privacy Policy · Snapfly",
    desc_privacy="Snapfly collects no data. It runs entirely on your Mac, and on its own it asks the internet only for the time.",
    title_support="Support · Snapfly",
    desc_support="Help with Snapfly, the screenshot line for the Mac, and how to reach us.",
    title_terms="Terms of Use · Snapfly",
    desc_terms="The terms for Snapfly and for Snapfly Pro, the subscription Apple sells through the App Store.",
    title_withdrawal="Right of Withdrawal · Snapfly",
    desc_withdrawal="How to withdraw from Snapfly Pro within 14 days, online at Apple, and how to cancel the subscription.",
    skip="Skip to content",
    nav_features="Features",
    nav_privacy="Privacy",
    nav_support="Support",
    nav_terms="Terms",
    nav_withdrawal="Withdrawal",
    lang_label="Language",
    brand_label="Color theme",
    brand_sunset="Original Sunset",
    brand_emerald="Emerald Petrol",
    brand_orange="Signature Orange",
    look_label="Design",
    look_airmail="Airmail",
    look_classic="Mac desktop",
    look_bold="Bold colour",
    menu_label="Snapfly",

    hero_sub="Every screenshot hangs on a line at the top of your screen. One click copies it or sends it into the chat you’re typing in, with names and other private details already covered.",
    cta="Download for Mac",
    badge_for="Download for",
    cta_note="Free · macOS 14 or later · Apple silicon and Intel",
    try_hint="Try it: send a screenshot with its paper plane, or all of them with the button over the chat. Drag one to change the order.",
    chat_title="Chat",
    chat_in="Can you send me yesterday’s invoice?",
    chat_reply="Got it, thanks!",
    chat_reply_all="Got them all, thanks!",
    send_all="Send all",
    send_all_label="Send all the screenshots to the chat",
    chat_placeholder="Message",
    chat_label="A chat window, the app in front",
    send_label="Send to chat",
    card_names=["Invoice", "Map", "Sales chart", "Calendar", "Sunset photo"],
    line_label="Screenshots hanging on Snapfly’s line",
    refill="New screenshots",

    send_h="All at once into the chat.",
    send_p="A send button sits over WhatsApp, ChatGPT and every other chat. It pastes all your screenshots right where you’re typing. Each one also has its own paper plane, and <span class='chord'><kbd>⌃</kbd><kbd>⌥</kbd><kbd>V</kbd></span> sends the newest. Hold the button to add a message.",
    keys=["control", "option", ""],
    keys_label="The shortcut Control, Option, V",
    eyebrows=dict(story="How it works", capture="Try it", send="Send", desk="Tidy up",
                  private="Privacy", say="Hide Part", menu="All features", styles="Line styles", start="Get started"),
    story_h="How a screenshot travels.",
    story_p="Follow one screenshot from your keyboard into a chat.",
    story=[
        ("Take it.", "Press <span class='chord'><kbd>⌃</kbd><kbd>⌥</kbd><kbd>S</kbd></span> and drag over what you need, or click a window."),
        ("It hangs on the line.", "The line comes down with it at the top of your screen, and nothing lands on the Desktop. One click copies it."),
        ("Private details get covered.", "The names, email addresses and account numbers you chose are covered in whatever leaves the line."),
        ("It flies into the chat.", "Click its paper plane, and it lands right where you were typing: in WhatsApp, ChatGPT or any other chat."),
        ("The line tucks itself away.", "What’s sent leaves the line, and an empty line goes back up. Your screen is clear for the next one."),
    ],

    desk_h="Your Desktop, finally clear.",
    desk_p="Screenshots skip the Desktop and hang on the line at once, with no floating thumbnail and no waiting. Drag one into a folder to keep it. The rest goes away when you’re done.",
    desk_file="Screenshot 2026-10-15 at 09.{m}.{s}",
    desk_label="A Desktop covered in screenshot files, which fly up onto the line",
    replay="Play again",

    priv_h="Private details stay private.",
    stamp_covered="Private details covered",
    priv_p="Before a screenshot goes to ChatGPT or a person, Snapfly covers what you choose: names, addresses, emails, phone numbers, bank cards and accounts, health details. What you add under Always Hide is always covered. Snapfly reads the text on your Mac, and the image file itself stays unchanged.",
    example="Example",
    inv=dict(title="Invoice 2026-1042", date="October 14, 2026", bill="Billing address",
             name="Lena Hoffmann", street="Lindenstraße 12", city="10969 Berlin",
             email="lena.hoffmann@example.com", phone="+49 30 1234 5678",
             items=[("Desk lamp", "1 × 49.00 €"), ("Cable set", "2 × 12.50 €")],
             total="Total", total_v="74.00 €", pay="Paid by bank transfer",
             iban="IBAN DE89 3704 0044 0532 0130 00"),

    menu_h="Hold a screenshot. The rest is right there.",
    menu_p="Press and hold any screenshot, or right-click it, for everything else it can do.",
    menu_hint="Point at an item to see what it does.",
    chat_app="Chat",
    menu_desc={
        "Copy": "Copies the screenshot, private details covered, ready for ⌘V anywhere.",
        "Copy Text": "Copies the words in it, read on your Mac, private details left out.",
        "Paste into %@": "Pastes it straight into the app in front, where you were typing.",
        "Make PDF": "Puts this screenshot, or all the ones you picked, in one PDF, a page each.",
        "Combine into one image": "Joins the screenshots you picked into one image, one under another or side by side.",
        "Pin": "Keeps it on the line when everything else is taken down.",
        "Translate Text": "Translates its text into your language with Apple’s translation, on your Mac. macOS 15 or later.",
        "Describe": "Writes a line about what it shows with Apple Intelligence, on your Mac, ready to send along.",
        "Quick Look": "A quick look at full size.",
        "Markup": "Draw, write, crop or sign on it.",
        "Hide Part…": "Drag a box over anything the covering missed. It stays hidden in whatever leaves the line.",
        "Show in Finder": "Shows the file where it’s saved.",
        "Discard": "Lets it go.",
    },

    chatbtn_label="Send all the screenshots to the chat",
    chatbtn_hold="Hold to add a message",
    caption_reply="Perfect, thank you!",

    cap_h="One click, and it’s on the line.",
    cap_p="Press <span class='chord'><kbd>⌃</kbd><kbd>⌥</kbd><kbd>S</kbd></span> or click the screenshot button at the edge. Drag over an area, click a window or take the whole screen, and it hangs on the line at once. With a timer and screen recording.",
    desk=dict(
        label="A Mac desktop with Snapfly on it. Everything on it works.",
        note="Everything here works, with the pointer, by touch or with the keyboard.",
        guide="Start the guide",
        clock="Fri Oct 23  9:41 AM",
        desktop="Desktop", browser="Browser", chat="Messages", trash="Trash", dock="Dock",
        close="Close", minimize="Minimize",
        url="flights.example", route="Berlin → Lisbon", when="Fri, Oct 23 · 1 adult",
        sort="Sort", sort_items=["Price", "Duration", "Departure"],
        flights=[("07:10 – 10:50", "3 h 40 min · Nonstop", "€89", 89, 220, 430),
                 ("09:30 – 13:05", "3 h 35 min · Nonstop", "€112", 112, 215, 570),
                 ("06:20 – 11:55", "5 h 35 min · 1 stop", "€97", 97, 335, 380)],
        cheapest="Cheapest",
        person="Lena", chat_in=["Did you find flights?", "Send me a screenshot!"], chat_reply="Perfect, thanks!", field="Message",
        line="Screenshots on the line", shot="Screenshot {n}", rec="Recording {n}",
        trash_empty="The Trash is empty.", put_back="Put Back", empty_trash="Empty Trash",
        toast=dict(taken="Screenshot taken", recorded="Recording saved", copied="Copied", paste="Paste in Messages",
                   removed="Screenshot removed", cleared="Line cleared", sent="Sent to Lena", closed="{app} closed",
                   restored="Put back", emptied="Trash emptied", timer_off="Timer cancelled",
                   button_off="Screenshot button hidden", nothing="Nothing on the line yet. Take a screenshot first.",
                   undo="Undo", open="Open"),
        step_of="Step {n} of {total}", show="Show me", skip="Skip", close_guide="Close guide", again="Start over",
        steps=[("Take a screenshot", "Click the round button at the edge, or press ⌃⌥S."),
               ("Choose an area", "Drag over part of the flight search. Return takes the whole screen."),
               ("It’s on the line", "Click the picture to copy it."),
               ("Open Messages", "Open the chat from the Dock. Snapfly shows its send button there."),
               ("Send with one click", "The button above the chat sends everything on the line."),
               ("Timer and recording", "Snapfly’s menu at the top has a timer and screen recording.")],
        done=("You did it", "That’s how simple Snapfly is. Get it for your Mac."),
    ),

    start_h="Start in four steps.",
    start_p="From the download to your first screenshot on the line.",
    start=[
        ("Download it", "Download Snapfly.zip and drag Snapfly into Applications. Signed and notarized by Apple."),
        ("Open it", "Snapfly lives in the menu bar. The first time, choose Turn on, and your screenshots hang on the line."),
        ("Allow it", "macOS asks once for Screen Recording and Accessibility. Settings › Permissions shows both."),
        ("Your first screenshot", "Press ⌃⌥S and drag over anything. One click copies it, and its paper plane sends it into the chat."),
    ],

    say_h="Say what to hide.",
    say_p="Hold a screenshot, choose Hide Part…, and say it in your own words, like “everything but the amount and the date”. Apple Intelligence understands the sentence, on your Mac. Or drag a box over it.",
    say_try="Try it: click an example, or write your own.",
    say_file="Screenshot 2026-10-23 at 09.41.12",
    say_label="The Hide Part window, with a bank transfer in it",
    say_hand="Drag over anything to hide it. Click a box to show it again.",
    rcpt=dict(title="Transfer sent", date="October 23, 2026 · 09:41", amount="€1,250.00",
              from_l="From", to_l="To", ref_l="Reference", addr_l="Address", email_l="Email", phone_l="Phone",
              from_name="Lena Hoffmann", from_iban="DE89 3704 0044 0532 0130 00",
              to_name="Jonas Weber", to_iban="DE02 1203 0000 0000 2020 51",
              ref="Rent for November", addr="Lindenstraße 12, 10969 Berlin",
              email="lena.hoffmann@example.com", phone="+49 30 1234 5678"),

    styles_h="Eight ways to hang.",
    styles_p="Pick what your screenshots hang on. Everything else works the same on each.",
    styles={
        "Clothesline": "Crooked photos swaying on clips.",
        "Glass shelf": "Upright on a shelf of Liquid Glass, like the Dock.",
        "Island": "Black, hanging from the top of the screen like the notch grown wide.",
        "Card stack": "A stack by the right edge that spreads out as you reach it, with a count on top.",
        "Wire": "Straight on a taut wire, still on their clips.",
        "Floating": "Alone in a row, with nothing behind them.",
        "Filmstrip": "Frames on a dark strip, with its holes along both edges.",
        "Fan": "Arcing down from the middle, like cards in a hand.",
    },

    design_h="Nothing leaves your Mac.",
    design_points=["No account.", "No ads.", "No analytics."],
    design_p="Reading text, covering, translating and describing all happen on your Mac, with Apple’s own frameworks. Nothing is uploaded unless you ask: Copy Link sends the one picture, and Sync with your iPhone sends covered copies through your own iCloud.",
    design_link="Read the privacy policy",

    close_h="Hang your first screenshot.",
    close_note="Free · macOS 14 or later · Apple silicon and Intel · 13 languages · Signed and notarized by Apple",

    footer_made=f"Made by {MAKER}.",
    footer_based="Based on Tendedero by Alejandro Buján, under the MIT License.",
    footer_tm="Mac and macOS are trademarks of Apple Inc.",
    footer_source="Source code",
    footer_contact="Contact",

    updated_label="Last updated",
    updated="November 28, 2026",
    legal_updated="November 28, 2026",

    privacy_title="Privacy Policy",
    privacy_short_h="In short",
    privacy_short="Snapfly collects no personal data. It works entirely on your Mac; the only things it asks on its own are the time, from an atomic clock, for the time stamp, and, if you turn on the proof of time, a signed time stamp on a recording’s fingerprint, never the recording. If you set up the AI assistant with your own key, a covered screenshot goes to Claude or ChatGPT only when you want it to. With Copy Link, a covered file waits behind a link for seven days, then it is deleted. If you turn on Sync, covered copies go to your iPhone through your own iCloud. This website sets no cookies and uses no analytics.",
    privacy=[
        ("Who is responsible",
         f"""<p>Snapfly is made by {MAKER}. For any question about privacy, write to <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>"""),
        ("The Snapfly app",
         """<ul>
<li><strong>No data is collected.</strong> Snapfly has no account, no analytics, no advertising and no tracking. It does not send your screenshots, their text or anything about you to us or to anyone else.</li>
<li><strong>Nothing leaves your Mac on its own.</strong> Reading the text in a screenshot, covering private details, searching, translating and describing all run on your Mac, with Apple’s frameworks.</li>
<li><strong>The time stamp.</strong> While Stamp the date and time is on, Snapfly asks the atomic clock of the PTB, Germany’s national metrology institute (ptbtime1.ptb.de), for the exact time of each new screenshot, the way a clock sets itself (NTP). Only that question goes out, with no data about you or your screenshots. With the stamp and the proof of time off and no AI assistant set up, the app never connects to the internet, except when you choose Check for Updates…: then it downloads the newest version from GitHub and sends nothing about you.</li>
<li><strong>The proof of time.</strong> While Prove when it was recorded is on, and when you choose Save Proof of Time… for a recording or a screenshot, Snapfly sends the file’s SHA-256 fingerprint, with a random number, to the time stamping authority of Sectigo (Europe) SL (timestamp.sectigo.com), or, should it not answer, to Sectigo’s public one or to Free TSA (freetsa.org), and gets back a signed time stamp. The fingerprint is a short code made from the file; the file cannot be rebuilt from it, and the file itself, its name and anything about you stay on your Mac.</li>
<li><strong>The AI assistant, only if you set it up.</strong> In Settings › AI Assistant you can give Snapfly your own API key for Claude (Anthropic) or ChatGPT (OpenAI). It stays in your Mac’s keychain. When you save it, open that pane or choose Check Again, Snapfly uses the key to ask Anthropic or OpenAI for the list of models it may use, to see that it works; nothing else goes with it. Only when you choose Write a Reply, Explain or Order Details for a screenshot does Snapfly send that screenshot, with its private details covered as for an AI chat, and what you write with it, straight from your Mac to Anthropic or OpenAI. If you turn on Find more with Claude (or ChatGPT) under Privacy, the words of each screenshot go there too, so that private details that were missed get covered; it is off until you turn it on. On the iPhone you set it up under More › AI Assistant; the key stays in the iPhone’s keychain, and only when you tap Explain in Protect Picture do the protected copy of that picture, never the original, and your questions about it go straight to Anthropic or OpenAI. If you turn on Find more with Claude (or ChatGPT) there, the words of each screenshot and photo you protect go there too, never the words of scanned pages or of PDF projects: those are covered on the iPhone alone. Requests to OpenAI ask it not to store them for later retrieval. What the provider does with them is set by its privacy policy and your account there, to which it bills each request. Nothing of it goes to us.</li>
<li><strong>Your own details, only if you add them.</strong> Under Always Hide, on the Mac and the iPhone, you can add your name, your address, bank cards and bank accounts, so that Snapfly covers them, in other spellings too. They stay in the keychain of the Mac or iPhone you add them on, only there and never in iCloud; a backup of the iPhone holds them only sealed to that same iPhone, and no other device can open them. Settings shows a card’s or an account’s number by its last four digits only. They are never sent and never logged, and before the words of a screenshot go to the AI assistant, with Find more with Claude (or ChatGPT) turned on, all your details in them are covered, and so is what your own rules cover.</li>
<li><strong>Links, only when you choose Copy Link.</strong> Snapfly then uploads that one photo, as it leaves the line, with its private details covered, or that recording or PDF, to Snapfly’s link service on Cloudflare (Cloudflare R2, in the developer’s account), and copies the link. Anyone with the link can see the file for seven days; then it is deleted for good, or sooner with Delete Link. When a chat app shows the link with a small picture, it fetches that picture itself and may keep its own copy, as it keeps what is sent in it; Snapfly cannot delete that. No name, account or address is stored with it; the service sees your IP address only to fend off too many uploads at once, and does not store it, and it counts how much everyone uploads together in a day, to keep within a limit. The links you made stay on your Mac, together with the key that deletes them.</li>
<li><strong>Syncing with the iPhone, only if you turn it on.</strong> If you turn on syncing on the Mac in Settings › Sync and on the iPhone under More › Mac and iCloud, Snapfly keeps the two in step through your own iCloud, in the private database of your Apple account, which only your devices signed in to it can read. What goes is the copy that leaves the line, with its private details covered, a small preview of it and facts about it: its name, when it was taken and which kinds of details are covered, never the covered words. Originals go only if you choose Originals too, and only those taken from then on. The contents of each record are encrypted with your iCloud keys; Apple encrypts the pictures in iCloud, end to end only if you have turned on Advanced Data Protection for iCloud. Nothing of it goes to us or through a server of Snapfly’s. Turn it off and nothing more goes; what is in iCloud stays until you remove Snapfly’s data in your iCloud settings.</li>
<li><strong>Connecting with a code, for another Apple account.</strong> When an iPhone on another Apple account enters the code your Mac shows under Settings › Sync › Show Code… (a new one every 30 seconds), and you say yes on the Mac, your Mac shares its synced screenshots through iCloud with that account alone. The iPhone then sees what your Mac syncs, and what it sends hangs on your line. To connect, short notes sealed with the code wait in Snapfly’s public iCloud database for about a minute: the devices’ names and an iCloud identifier that names no one. Disconnect… on the Mac takes the account off the share again.</li>
<li><strong>Your files.</strong> Snapfly reads the screenshots in the folders you let it watch, and in the Mac App Store edition the Snapfly folder in Pictures, and the photos and PDFs you bring to it yourself. It copies, sends, moves or deletes a screenshot only when you ask it to, or, if you leave that setting on, after you have sent it into a chat. A photo or PDF you bring stays where it is, unchanged. What leaves the line is a copy: a photo without where and with what it was taken, a PDF drawn again page by page with the details you chose covered. Cover Files does the same with many files at once and saves each copy in a new folder you choose; they are read on your Mac, unless Find more with Claude or ChatGPT is on under Privacy: then the words of each file go there.</li>
<li><strong>Copied images.</strong> If you turn on Hang copied images, Snapfly looks at images you copy, to hang them on the line. It leaves alone anything copied together with text or a file, and anything a password manager marks as private.</li>
<li><strong>The Accessibility permission</strong> lets the send button paste a screenshot into the app you are using, by pressing ⌘V there. While you take a screenshot, smart selection uses it to ask the app under the pointer where a picture or a button sits there, to outline it: only where things are, and nothing of it leaves your Mac. While it captures a whole page, Snapfly uses it to scroll the page and to ask the app where a few things on it sit, to tell how far each scroll moved it: only where they are, and nothing of it leaves your Mac. While you record a guide, Snapfly uses it to ask the app you click what was clicked there. While the time stamp is on, it asks Firefox, and a few other browsers that cannot be asked otherwise, for the address of the page a screenshot shows. Snapfly uses it for nothing else. You can turn it off at any time in System Settings › Privacy &amp; Security › Accessibility.</li>
<li><strong>The Screen Recording permission</strong> lets Snapfly take the screenshots and recordings you ask for, with ⌃⌥S, the screenshot button, Record Screen or Record a Guide. It captures only when you ask, and what it takes stays on your Mac.</li>
<li><strong>Guides.</strong> While you record a guide, Snapfly takes a screenshot at each click and asks the app you clicked, through Accessibility, what was clicked there: its kind and its name, never what you type. Snapfly does not record what you type. The guide and its screenshots stay on your Mac, in Snapfly’s own folder, the last 20 of them, until you delete them. What you send or save from a guide has its private details covered.</li>
<li><strong>The workspace, only if you turn it on.</strong> In Settings › Workspace you can have Snapfly keep screenshots in a folder on your Desktop, with a folder for each kind. It stays on your Mac and is yours: Snapfly reads and writes only in that folder, moves screenshots between its folders when you ask, and moves them to the Trash only when you choose Move to Trash or Delete…, which asks first. Turning it off or removing the app deletes nothing. If iCloud Drive keeps your Desktop, Apple copies the folder to iCloud, whether private details are covered or not; that is Apple’s service and your choice.</li>
<li><strong>Sound in screen recordings, only if you choose it.</strong> In Settings › General you can have recordings take the Mac’s sound, your microphone or both. macOS asks you before the microphone is used for the first time. The sound is only in the recording, stays on your Mac like it, and goes nowhere.</li>
<li><strong>Captions are heard on your Mac.</strong> Make Captions in Studio has macOS’s speech recognition hear a recording’s sound on your Mac alone, never on a server, and macOS asks you first. The captions stay with the recording on your Mac, and nothing is sent anywhere.</li>
<li><strong>Browsers.</strong> So that the send button shows only on chat websites, Snapfly asks the browser in front for the address of the page that is open, once you allow it. While the time stamp is on, the stamp of a new screenshot also shows the whole address of the page that was open in the browser the screenshot shows, as evidence needs it, without a user name or password written into it; and while a screen recording runs with the stamp on, Snapfly asks the browser the recording shows (for a whole screen, the one in front) for its page about once a second, keeps the pages with the recording on your Mac and draws them into the video. An address can hold a search, an email address or a sign-in link; the stamp goes with every copy that leaves the line, and the address with it. Snapfly sends the addresses nowhere and reads nothing else from the browser.</li>
<li>Settings › Permissions shows each of these, whether it is allowed, and how to change it.</li>
<li><strong>What is read stays in memory, briefly.</strong> So that a screenshot need not be read again after a setting changes, Snapfly keeps the text read in the last few pictures in memory, never on disk; the iPhone app forgets it as soon as it goes to the background, unless you turn on Faster picture processing (below). The iPhone app remembers which screenshots you protected lately only by their identifier in Photos. How long each step of covering took is written to the device’s log only as a number, never a word that was read.</li>
<li><strong>Scanning, and photos of documents, on the iPhone.</strong> A scanned page or a photo of a page is straightened, brightened and checked on the iPhone, and stays only in memory until you save or share it. A photo you choose with Protect a Photo is looked at on the iPhone alone, to tell a photographed document from a screenshot, and is only cleaned up when you tap Clean Up. The name for scanned pages is suggested by Apple Intelligence on the iPhone, from the words outside the covers alone; nothing of it leaves the iPhone. The text of scanned pages (as Text in Save and Share, and under Show Text) is read on the iPhone from the covered pages, so nothing that is covered is in it: not on screen, not in search, not in the translation, not read aloud. Read Aloud uses the iPhone’s own voice; Translate hands the text to the system’s translation, and Snapfly sends nothing itself. Your corrections to the text stay in memory while the scan is open; a TXT or CSV file is made only when you share it. When you tap an AI chat like Claude or ChatGPT, it gets the covered copy, never the original, with a question if you want one; Snapfly holds no key for it and sends nothing itself: you have the conversation in your own app.</li>
<li><strong>PDF projects stay protected on the iPhone.</strong> A PDF project keeps copies of the files you add, and the order of its pages, in Snapfly’s own storage on the iPhone: with complete file protection, unreadable while the iPhone is locked, left out of backups and never synced. The files themselves are never changed. A PDF’s password is asked each time it opens and never kept. Delete a project and its copies are gone. With covers, every page of the saved PDF is a picture, its private details covered and its text read from the covered page. What you cover by hand on a page stays with the project, only where it lies and never a word, and is covered in every copy made of it.</li>
<li><strong>Faster picture processing on the iPhone, only if you turn it on.</strong> It is off until you turn it on in Settings, after a page that explains what it does; letting Snapfly see your photos is not a yes to it. Then the iPhone reads your pictures from the last 60 days ahead of time: screenshots only, all the photos you allowed, or only the photos you pick. The words read, where they are and which kinds of details they hold stay on the iPhone alone, in Snapfly’s own folder, locked while the iPhone is locked and left out of backups. Nothing of it is sent anywhere, and photos that are only in iCloud are not downloaded for it. Pause stops it, Delete Local Index deletes everything prepared, and turning it off deletes it too.</li>
<li><strong>Your settings</strong>, such as the line style and what to cover, are stored on your Mac only.</li>
</ul>"""),
        ("Apple’s services",
         """<p>Translate Text uses Apple’s translation on your Mac; macOS may download language files from Apple for it. Describe, and Hide Part when you say what to hide in a sentence, use Apple Intelligence on your Mac. When you get Snapfly from the Mac App Store or TestFlight, Apple handles that under its own privacy policy. If you have agreed to share analytics with app developers, Apple may give us anonymous crash reports and usage statistics, which we use only to fix problems. See <a href="https://www.apple.com/legal/privacy/">Apple’s privacy policy</a>.</p>"""),
        ("Snapfly Pro",
         """<p>Snapfly Pro, the optional subscription, is bought in the app through Apple’s App Store. Apple handles the payment and your Apple account under its own privacy policy. We receive no name, email address or payment details from Apple, only its sales and subscription reports, which show figures such as purchases by country and product, not who made them. To know whether Pro is open, Snapfly from the App Store asks the App Store on your device whether a subscription is active, and the App Store may check that with Apple. Snapfly keeps only the answer, on the device, and sends nothing about it to us.</p>"""),
        ("This website",
         """<p>This website is hosted on GitHub Pages, a service of GitHub, Inc. in the United States. When you visit it, GitHub’s servers receive technical data such as your IP address and browser, and GitHub logs it to keep the service secure. We have no access to those logs. The legal basis is our legitimate interest in offering this website securely (Art. 6(1)(f) GDPR). See the <a href="https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement">GitHub Privacy Statement</a>.</p>
<p>The website sets no cookies, loads nothing from other services and uses no analytics. If you pick a language, your browser remembers it in its local storage. That never leaves your device.</p>"""),
        ("Email",
         """<p>If you write to us, we use your email address and your message only to answer you, and delete them once they are no longer needed (Art. 6(1)(b) and (f) GDPR).</p>"""),
        ("Children",
         """<p>Snapfly collects no data from anyone, children included.</p>"""),
        ("Your rights",
         """<p>Under the GDPR you have the right to access, correct and delete your data, to restrict or object to its processing, and to data portability. You may also complain to a data protection supervisory authority. As Snapfly holds no data about you, these will rarely apply, but you can write to us at any time.</p>"""),
        ("Changes",
         """<p>If this policy changes, we update this page and the date at the top.</p>"""),
    ],

    # In the terms and the withdrawal page a number keeps its unit, and the
    # phone number its digits, on one line (\u00a0, a no-break space).
    terms_title="Terms of Use",
    terms_short="Snapfly is free. Snapfly Pro is an optional subscription that Apple sells through the App Store. Covering private details is never part of Pro.",
    terms=[
        ("1. Scope and provider",
         f"""<p>These terms apply to the Snapfly apps for the Mac and the iPhone and to the Snapfly Pro subscription. The apps are provided by {MAKER} (“we”). You can reach us at <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>"""),
        ("2. Snapfly is free",
         """<p>Snapfly is free and works without an account. You get it from this website or from the App Store.</p>"""),
        ("3. Snapfly Pro",
         f"""<p>Snapfly Pro is an optional subscription that renews automatically, by the month or by the year. You take it out in the app, through the App Store. For customers in the European Union, the seller is Apple Distribution International Ltd. (“Apple”), and the purchase is governed by <a href="{APPLE_TERMS_EU}">Apple’s Media Services Terms and Conditions</a> in the edition for your country.</p>
<p>The app shows you the price and the period before you subscribe, and Apple’s purchase sheet shows them again. The contract with Apple is made when you confirm the purchase in that sheet. Apple bills you and takes the payment. One subscription opens Pro in Snapfly from the App Store on the Mac and on the iPhone, when both are signed in with the same Apple account.</p>
<p>Until Pro begins, every feature is free. If you use Snapfly on a Mac or an iPhone before Pro begins, every feature stays available on it afterwards, even without Pro. Covering private details is never part of Pro.</p>"""),
        ("4. Renewal and cancelling",
         f"""<p>The subscription renews automatically for the same period at the price shown, unless you cancel it at least 24\u00a0hours before the current period ends. If the app offers a free trial, the trial turns into a paid subscription in the same way, unless you cancel at least 24\u00a0hours before it ends. You can cancel at any time in your Apple account, under <a href="{APPLE_SUBSCRIPTIONS}">Subscriptions</a>. The subscription then ends when the period you have paid for is over.</p>
<p>If the price goes up, Apple tells you by email at least 30\u00a0days ahead. If you don’t agree, you can cancel free of charge before the new price applies. Where your consent is needed, Apple asks for it; without it, the subscription ends before the new price applies.</p>"""),
        ("5. Withdrawal",
         """<p>As a consumer, you can withdraw from buying Snapfly Pro within 14\u00a0days. How to do it, online too, and when the right ends early, is set out on the <a href="withdrawal.html">Right of Withdrawal</a> page.</p>"""),
        ("6. Licence",
         f"""<p>Snapfly from the App Store is licensed to you under Apple’s <a href="{APPLE_EULA}">Licensed Application End User License Agreement</a> (Standard EULA), together with these terms. Snapfly’s source code is public on <a href="{REPO}">GitHub</a>; its licence is in the LICENSE file there.</p>"""),
        ("7. What we can promise",
         """<p>We make Snapfly with care, but we cannot promise that it is free of errors or always available. Snapfly keeps developing, so its features can change. The features Pro adds are listed in the app. Your rights under the law are not affected.</p>"""),
        ("8. Liability",
         """<p>We are liable without limit for intent and gross negligence, for injury to life, body or health, under the German Product Liability Act and where we have given a guarantee.</p>
<p>For slight negligence, we are liable only if we breach an essential obligation: one that makes the contract possible in the first place and on which you may regularly rely. Our liability is then limited to the damage that is typical and foreseeable for a contract like this.</p>
<p>Otherwise, we are not liable.</p>"""),
        ("9. Privacy",
         """<p>How Snapfly handles data is set out in the <a href="privacy.html">privacy policy</a>.</p>"""),
        ("10. Governing law and disputes",
         """<p>German law applies. As a consumer, you keep the protection of the mandatory law of the country where you habitually live.</p>
<p>We are neither obliged nor willing to take part in dispute resolution proceedings before a consumer arbitration board.</p>"""),
        ("11. Changes",
         """<p>The version on this page applies from the date shown at the top. If these terms change to your disadvantage, the change applies to a running subscription only once you agree to it.</p>"""),
    ],

    withdrawal_title="Right of Withdrawal",
    withdrawal_short="Snapfly Pro is sold by Apple. You can withdraw from your purchase within 14\u00a0days, online at Apple, without giving a reason. You can cancel the subscription at any time.",
    withdrawal_button="Withdraw from contract",
    withdrawal_cancel="Cancel contracts here",
    withdrawal=[
        ("1. Who sells Snapfly Pro",
         f"""<p>For customers in the European Union, Snapfly Pro is sold by Apple Distribution International Ltd. (“Apple”), as the merchant of record. {MAKER} provides the app. The purchase is governed by <a href="{APPLE_TERMS_EU}">Apple’s Media Services Terms and Conditions</a> in the edition for your country. This page sets out what they say about withdrawal and cancelling; where the two differ, Apple’s terms apply.</p>"""),
        ("2. Your right of withdrawal",
         """<p>You can withdraw from your purchase within 14\u00a0days of receiving Apple’s receipt, without giving any reason. For a subscription, this applies when you first subscribe, not to its renewals. To meet the deadline, it is enough to send your withdrawal before the 14\u00a0days are over.</p>"""),
        ("3. Withdraw online",
         """<p>Apple offers a withdrawal function online:</p>
<ol>
<li>Choose “Withdraw from contract” above, or the same button on the Snapfly Pro screen in the app, and sign in with your Apple account.</li>
<li>In your purchase history, choose the Snapfly Pro purchase, then “Withdraw Transaction”.</li>
<li>Choose “Next”, then “Confirm”.</li>
<li>Apple promptly sends you a confirmation of receipt by email, with what you withdrew and the date and time it arrived.</li>
</ol>"""),
        ("4. Other ways to withdraw",
         f"""<p>You can also withdraw by sending Apple a clear statement of your decision, by letter or by email, to:</p>
<p>{ADI_LINES}</p>
<p>You may use the model form below, but you don’t have to.</p>
<blockquote>
<p><strong>Model withdrawal form</strong></p>
<p>(Complete and return this form only if you wish to withdraw from the contract.)</p>
<ul>
<li>To {ADI_ONE_LINE}:</li>
<li>I/We (*) hereby give notice that I/We (*) withdraw from my/our (*) contract for the provision of the following service: Snapfly Pro, order ID [from Apple’s receipt]</li>
<li>Ordered on (*)/received on (*)</li>
<li>Name of consumer(s)</li>
<li>Address of consumer(s)</li>
<li>Email address of the Apple account</li>
<li>Signature of consumer(s) (only if this form is notified on paper)</li>
<li>Date</li>
</ul>
<p>(*) Delete as appropriate.</p>
</blockquote>"""),
        ("5. Effects of withdrawal",
         """<p>Apple refunds your payment within 14\u00a0days of receiving your withdrawal. It uses the same means of payment you used for the purchase, and the refund costs you nothing.</p>"""),
        ("6. When the right ends early",
         """<p>Under Apple’s terms, you can no longer withdraw once delivery has begun with your express consent and your acknowledgement that you thereby lose your right of withdrawal.</p>"""),
        ("7. Cancelling a subscription",
         f"""<p>You can cancel at any time in your Apple account, under <a href="{APPLE_SUBSCRIPTIONS}">Subscriptions</a>. The subscription then ends when the period you have paid for is over. If your home country is Germany, <a href="{APPLE_TERMS_DE}">Apple’s terms for Germany</a> also give you the right to cancel at any time with immediate effect and get a pro rata refund. For this, contact Apple Support or call 0800\u00a06645\u00a0451. Apple explains how to cancel in <a href="https://support.apple.com/en-us/118428">Cancel a subscription from Apple</a>.</p>"""),
        ("8. Questions",
         f"""<p>If you have questions about Snapfly Pro, write to <a href="mailto:{EMAIL}">{EMAIL}</a>. Send the withdrawal itself to Apple, as described above.</p>"""),
    ],

    support_title="Support",
    support_intro="Questions, problems or ideas? Write to us in English, German or Arabic.",
    support_mail="Email us",
    support_subject="Snapfly",
    faq_h="Questions and answers",
    faq=[
        ("How do I install Snapfly?",
         """<p>Download Snapfly.zip, open it and drag Snapfly into your Applications folder. It is signed and notarized by Apple, so it opens like any other app. Snapfly lives in the menu bar and has no Dock icon.</p>"""),
        ("How do my screenshots get onto the line?",
         """<p>The first time Snapfly opens, it offers to handle your screenshots. Choose Turn on, and every screenshot you take hangs on the line instead of landing on your Desktop. You can change it any time with Handle screenshots in Snapfly’s menu in the menu bar.</p>
<p>In the Mac App Store edition, open the Screenshot app, click Options, choose Other Location and pick the Snapfly folder in Pictures.</p>"""),
        ("How do I bring the line down?",
         """<p>Rest the pointer at the top edge of the screen, in the menu bar, and the line glides down. Or press <span class='chord'><kbd>⌃</kbd><kbd>⌥</kbd><kbd>T</kbd></span>. Move away and it tucks itself away again.</p>"""),
        ("How do I take a screenshot with Snapfly?",
         """<p>Press <span class='chord'><kbd>⌃</kbd><kbd>⌥</kbd><kbd>S</kbd></span>, or click the screenshot button at the edge of the screen. Then drag over an area, click a window, or press Return for the whole screen. It hangs on the line at once. The first time, macOS asks you to allow Screen Recording for Snapfly.</p>
<p>For a menu that closes when you click, choose Take Screenshot with Timer in Snapfly’s menu in the menu bar and pick the seconds, then open the menu before the countdown ends.</p>"""),
        ("How do I record the screen?",
         """<p>Choose Record Screen in Snapfly’s menu in the menu bar, or press <span class='chord'><kbd>⌃</kbd><kbd>⌥</kbd><kbd>R</kbd></span>. Drag over an area or click a window. To stop, click the red button at the bottom of the screen. The recording hangs on the line; hold it and choose Make GIF to turn it into a GIF.</p>"""),
        ("Can I send a message with the photos?",
         """<p>Press and hold the send button over the chat, or right-click it and choose Send with a Message…. Write your message and press Return: the photos go first, then your words.</p>"""),
        ("How do I change the order on the line?",
         """<p>Drag a screenshot left or right along the line. Send all and Copy all keep that order. With VoiceOver, use Move Earlier and Move Later.</p>"""),
        ("How do I send a screenshot into a chat?",
         """<p>Click into the chat’s message field, then click the paper plane on a screenshot. Or press <span class='chord'><kbd>⌃</kbd><kbd>⌥</kbd><kbd>V</kbd></span> to send the newest one. To send several at once, ⌘-click them first.</p>"""),
        ("The send button says “Not allowed yet”.",
         """<p>Sending presses ⌘V for you, and macOS asks for the Accessibility permission for that. Settings › Permissions in Snapfly shows each permission it uses, whether it is allowed, and one button to allow it.</p>
<ol>
<li>Open System Settings › Privacy &amp; Security › Accessibility.</li>
<li>If Snapfly is in the list, switch it on.</li>
<li>If it isn’t, click +, choose Snapfly in Applications, click Open and switch it on.</li>
<li>Quit Snapfly and open it again.</li>
</ol>"""),
        ("How do I make a PDF?",
         """<p>Press and hold a screenshot, or right-click it, and choose Make PDF. To put several screenshots in one PDF, ⌘-click them first, then click the PDF button on the tag at the end of the line. A whole page of a website goes on sheets of A4 or US Letter, sharp and cut between lines: choose Capture Whole Page as PDF in the menu bar, and the PDF hangs ready to send once the page is captured.</p>"""),
        ("How do I cover private details?",
         """<p>Open Settings › Privacy and check what to cover. To cover anything it missed, hold the screenshot and choose Hide Part…, then drag over it or say what to hide, like “everything but the amount and the date”.</p>"""),
        ("Which Macs does Snapfly run on?",
         """<p>macOS 14 Sonoma or later, on Apple silicon and Intel. Translate Text needs macOS 15. Describe writes with Apple Intelligence where your Mac has it, and uses the screenshot’s title otherwise.</p>"""),
        ("How do I uninstall Snapfly?",
         """<p>Quit it from its menu in the menu bar, then drag Snapfly from Applications to the Trash. Screenshots you kept stay where you saved them.</p>"""),
        ("Something else isn’t working.",
         f"""<p>Write to <a href="mailto:{EMAIL}">{EMAIL}</a> with your macOS version and what happened. A screenshot helps. You can also <a href="{REPO}/issues">open an issue on GitHub</a>.</p>"""),
    ],

    notfound_title="Page not found",
    notfound_p="This page isn’t on the line.",
    notfound_link="Go to the home page",
)

TEXT["de"] = dict(
    dir="ltr",
    title_home="Snapfly: Bildschirmfotos, einen Klick von jedem Chat entfernt",
    desc_home="Snapfly hängt jedes Bildschirmfoto an eine Leine oben auf dem Bildschirm deines Mac – bereit zum Kopieren oder Senden in jeden Chat, private Angaben verdeckt. Kostenlos ab macOS 14.",
    title_privacy="Datenschutzerklärung · Snapfly",
    desc_privacy="Snapfly erhebt keine Daten. Die App läuft vollständig auf deinem Mac, und von sich aus fragt sie das Internet nur nach der Uhrzeit.",
    title_support="Support · Snapfly",
    desc_support="Hilfe zu Snapfly, der Leine für Bildschirmfotos auf dem Mac, und wie du uns erreichst.",
    title_terms="AGB · Snapfly",
    desc_terms="Die Allgemeinen Geschäftsbedingungen für Snapfly und für Snapfly Pro, das Abonnement, das Apple über den App Store verkauft.",
    title_withdrawal="Widerruf · Snapfly",
    desc_withdrawal="Wie du Snapfly Pro innerhalb von 14 Tagen widerrufst, online bei Apple, und wie du das Abonnement kündigst.",
    skip="Zum Inhalt springen",
    nav_features="Funktionen",
    nav_privacy="Datenschutz",
    nav_support="Support",
    nav_terms="AGB",
    nav_withdrawal="Widerruf",
    lang_label="Sprache",
    brand_label="Farbthema",
    brand_sunset="Original Sunset",
    brand_emerald="Emerald Petrol",
    brand_orange="Signature Orange",
    look_label="Design",
    look_airmail="Luftpost",
    look_classic="Mac-Schreibtisch",
    look_bold="Kräftige Farbe",
    menu_label="Snapfly",

    hero_sub="Jedes Bildschirmfoto hängt an einer Leine oben auf deinem Bildschirm. Ein Klick kopiert es oder schickt es in den Chat, in dem du gerade schreibst – Namen und andere private Angaben schon verdeckt.",
    cta="Für Mac laden",
    badge_for="Laden für",
    cta_note="Kostenlos · ab macOS 14 · Apple Silicon und Intel",
    try_hint="Probier’s aus: Schick ein Bild mit seinem Papierflieger oder alle mit der Taste über dem Chat. Zieh ein Bild, um die Reihenfolge zu ändern.",
    chat_title="Chat",
    chat_in="Kannst du mir die Rechnung von gestern schicken?",
    chat_reply="Ist angekommen, danke!",
    chat_reply_all="Alle angekommen, danke!",
    send_all="Alle senden",
    send_all_label="Alle Bildschirmfotos in den Chat senden",
    chat_placeholder="Nachricht",
    chat_label="Ein Chatfenster, die App im Vordergrund",
    send_label="In den Chat senden",
    card_names=["Rechnung", "Karte", "Umsatzdiagramm", "Kalender", "Foto vom Sonnenuntergang"],
    line_label="Bildschirmfotos an der Leine von Snapfly",
    refill="Neue Bildschirmfotos",

    send_h="Alle auf einmal in den Chat.",
    send_p="Über WhatsApp, ChatGPT und jedem anderen Chat sitzt eine Senden-Taste. Sie setzt alle Bildschirmfotos genau dort ein, wo du schreibst. Jedes hat auch einen eigenen Papierflieger, und <span class='chord'><kbd>⌃</kbd><kbd>⌥</kbd><kbd>V</kbd></span> schickt das neueste. Halt die Taste gedrückt, um eine Nachricht dazuzuschreiben.",
    keys=["ctrl", "alt", ""],
    keys_label="Das Kürzel Control, Option, V",
    eyebrows=dict(story="So funktioniert’s", capture="Zum Ausprobieren", send="Senden", desk="Aufräumen",
                  private="Datenschutz", say="Bereich verdecken", menu="Alle Funktionen", styles="Stile", start="Loslegen"),
    story_h="So reist ein Bildschirmfoto.",
    story_p="Folg einem Bildschirmfoto von deiner Tastatur bis in einen Chat.",
    story=[
        ("Aufnehmen.", "Drück <span class='chord'><kbd>⌃</kbd><kbd>⌥</kbd><kbd>S</kbd></span> und zieh über das, was du brauchst, oder klick auf ein Fenster."),
        ("Es hängt an der Leine.", "Die Leine kommt damit oben auf deinem Bildschirm herunter, auf dem Schreibtisch landet nichts. Ein Klick kopiert es."),
        ("Privates wird verdeckt.", "Die Namen, E-Mail-Adressen und Kontonummern, die du gewählt hast, sind in allem verdeckt, was die Leine verlässt."),
        ("Es fliegt in den Chat.", "Klick auf seinen Papierflieger, und es landet dort, wo du gerade geschrieben hast: in WhatsApp, ChatGPT oder jedem anderen Chat."),
        ("Die Leine verschwindet wieder.", "Was gesendet ist, verlässt die Leine, und eine leere Leine fährt wieder hoch. Dein Bildschirm ist frei für das nächste."),
    ],

    desk_h="Endlich ein aufgeräumter Schreibtisch.",
    desk_p="Bildschirmfotos landen nicht mehr auf dem Schreibtisch, sondern sofort an der Leine – ohne schwebende Vorschau, ohne Warten. Zieh eines in einen Ordner, um es zu behalten. Der Rest verschwindet, wenn du fertig bist.",
    desk_file="Bildschirmfoto 2026-10-15 um 09.{m}.{s}",
    desk_label="Ein Schreibtisch voller Bildschirmfotos, die nach oben an die Leine fliegen",
    replay="Noch mal abspielen",

    priv_h="Private Angaben bleiben privat.",
    stamp_covered="Private Angaben verdeckt",
    priv_p="Bevor ein Bildschirmfoto an ChatGPT oder einen Menschen geht, verdeckt Snapfly, was du wählst: Namen, Adressen, E-Mails, Telefonnummern, Bankkarten und Konten, Gesundheitsdaten. Was du unter „Immer verbergen“ einträgst, ist immer verdeckt. Snapfly liest den Text auf deinem Mac, und die Bilddatei selbst bleibt unverändert.",
    example="Beispiel",
    inv=dict(title="Rechnung 2026-1042", date="14. Oktober 2026", bill="Rechnungsadresse",
             name="Lena Hoffmann", street="Lindenstraße 12", city="10969 Berlin",
             email="lena.hoffmann@example.com", phone="+49 30 1234 5678",
             items=[("Schreibtischlampe", "1 × 49,00 €"), ("Kabelset", "2 × 12,50 €")],
             total="Gesamt", total_v="74,00 €", pay="Bezahlt per Überweisung",
             iban="IBAN DE89 3704 0044 0532 0130 00"),

    menu_h="Halt ein Bild gedrückt. Alles andere ist gleich da.",
    menu_p="Halt ein Bildschirmfoto gedrückt oder klick mit rechts darauf – dann siehst du alles, was es noch kann.",
    menu_hint="Zeig auf einen Eintrag, um zu sehen, was er macht.",
    chat_app="Chat",
    menu_desc={
        "Copy": "Kopiert das Bildschirmfoto, private Angaben verdeckt, bereit für ⌘V überall.",
        "Copy Text": "Kopiert die Wörter darin, gelesen auf deinem Mac, private Angaben ausgelassen.",
        "Paste into %@": "Setzt es direkt in die App im Vordergrund ein, dort, wo du gerade schreibst.",
        "Make PDF": "Legt dieses Bildschirmfoto oder alle ausgewählten in ein PDF, jedes auf eine Seite.",
        "Combine into one image": "Fügt die ausgewählten Bildschirmfotos zu einem Bild zusammen, untereinander oder nebeneinander.",
        "Pin": "Hält es an der Leine, wenn alles andere abgenommen wird.",
        "Translate Text": "Übersetzt den Text mit Apples Übersetzung in deine Sprache, auf deinem Mac. Ab macOS 15.",
        "Describe": "Schreibt mit Apple Intelligence eine Zeile dazu, was es zeigt, auf deinem Mac, bereit zum Mitsenden.",
        "Quick Look": "Ein schneller Blick in voller Größe.",
        "Markup": "Zeichnen, schreiben, zuschneiden oder unterschreiben.",
        "Hide Part…": "Zieh ein Rechteck über alles, was nicht verdeckt wurde. Es bleibt verborgen, was immer die Leine verlässt.",
        "Show in Finder": "Zeigt die Datei dort, wo sie gespeichert ist.",
        "Discard": "Lässt es los.",
    },

    chatbtn_label="Alle Bildschirmfotos in den Chat senden",
    chatbtn_hold="Gedrückt halten für eine Nachricht",
    caption_reply="Perfekt, danke dir!",

    cap_h="Ein Klick, und es hängt an der Leine.",
    cap_p="Drück <span class='chord'><kbd>⌃</kbd><kbd>⌥</kbd><kbd>S</kbd></span> oder klick auf die Bildschirmfoto-Taste am Rand. Zieh über einen Bereich, klick auf ein Fenster oder nimm den ganzen Bildschirm – es hängt sofort an der Leine. Mit Timer und Bildschirmaufnahme.",
    desk=dict(
        label="Ein Mac-Schreibtisch mit Snapfly. Alles darauf funktioniert.",
        note="Alles hier funktioniert – mit Zeiger, Touch oder Tastatur.",
        guide="Anleitung starten",
        clock="Fr. 23. Okt.  09:41",
        desktop="Schreibtisch", browser="Browser", chat="Nachrichten", trash="Papierkorb", dock="Dock",
        close="Schließen", minimize="Minimieren",
        url="flights.example", route="Berlin → Lissabon", when="Fr., 23. Okt. · 1 Erwachsener",
        sort="Sortieren", sort_items=["Preis", "Dauer", "Abflug"],
        flights=[("07:10 – 10:50", "3 Std. 40 Min. · Direkt", "89 €", 89, 220, 430),
                 ("09:30 – 13:05", "3 Std. 35 Min. · Direkt", "112 €", 112, 215, 570),
                 ("06:20 – 11:55", "5 Std. 35 Min. · 1 Stopp", "97 €", 97, 335, 380)],
        cheapest="Am günstigsten",
        person="Lena", chat_in=["Hast du schon Flüge gefunden?", "Schick mir einen Screenshot!"], chat_reply="Perfekt, danke!", field="Nachricht",
        line="Bildschirmfotos an der Leine", shot="Bildschirmfoto {n}", rec="Aufnahme {n}",
        trash_empty="Der Papierkorb ist leer.", put_back="Zurücklegen", empty_trash="Papierkorb leeren",
        toast=dict(taken="Bildschirmfoto aufgenommen", recorded="Aufnahme gespeichert", copied="Kopiert", paste="In Nachrichten einfügen",
                   removed="Bildschirmfoto entfernt", cleared="Leine geleert", sent="An Lena gesendet", closed="{app} geschlossen",
                   restored="Zurückgelegt", emptied="Papierkorb geleert", timer_off="Timer abgebrochen",
                   button_off="Bildschirmfoto-Taste ausgeblendet", nothing="Noch nichts an der Leine. Mach zuerst ein Bildschirmfoto.",
                   undo="Rückgängig", open="Öffnen"),
        step_of="Schritt {n} von {total}", show="Zeig es mir", skip="Überspringen", close_guide="Anleitung schließen", again="Noch einmal",
        steps=[("Bildschirmfoto aufnehmen", "Klick auf die runde Taste am Rand oder drück ⌃⌥S."),
               ("Bereich auswählen", "Zieh über einen Teil der Flugsuche. Return nimmt den ganzen Bildschirm."),
               ("Es hängt an der Leine", "Klick auf das Bild, um es zu kopieren."),
               ("Nachrichten öffnen", "Öffne den Chat im Dock. Snapfly zeigt dort seine Senden-Taste."),
               ("Mit einem Klick senden", "Die Taste über dem Chat schickt alles von der Leine."),
               ("Timer und Aufnahme", "Im Snapfly-Menü oben findest du Timer und Bildschirmaufnahme.")],
        done=("Geschafft", "So einfach ist Snapfly. Hol es dir für deinen Mac."),
    ),

    start_h="In vier Schritten startklar.",
    start_p="Vom Download bis zu deinem ersten Bildschirmfoto an der Leine.",
    start=[
        ("Laden", "Lade Snapfly.zip und zieh Snapfly in „Programme“. Von Apple signiert und beglaubigt."),
        ("Öffnen", "Snapfly lebt in der Menüleiste. Wähl beim ersten Mal „Einschalten“, dann hängen deine Bildschirmfotos an der Leine."),
        ("Erlauben", "macOS fragt einmal nach Bildschirmaufnahme und Bedienungshilfen. Einstellungen › Berechtigungen zeigt beides."),
        ("Das erste Bild", "Drück ⌃⌥S und zieh über irgendetwas. Ein Klick kopiert es, sein Papierflieger schickt es in den Chat."),
    ],

    say_h="Sag, was verdeckt wird.",
    say_p="Halt ein Bildschirmfoto gedrückt, wähl „Bereich verdecken …“ und sag es in deinen Worten, etwa „alles außer Betrag und Datum“. Apple Intelligence versteht den Satz, auf deinem Mac. Oder zieh ein Rechteck darüber.",
    say_try="Probier’s aus: Klick auf ein Beispiel oder schreib selbst etwas.",
    say_file="Bildschirmfoto 2026-10-23 um 09.41.12",
    say_label="Das Fenster „Bereich verdecken“ mit einer Überweisung darin",
    say_hand="Zieh über alles, was verdeckt werden soll. Klick auf ein Feld, um es wieder zu zeigen.",
    rcpt=dict(title="Überweisung ausgeführt", date="23. Oktober 2026 · 09:41", amount="1.250,00 €",
              from_l="Von", to_l="An", ref_l="Verwendungszweck", addr_l="Adresse", email_l="E-Mail", phone_l="Telefon",
              from_name="Lena Hoffmann", from_iban="DE89 3704 0044 0532 0130 00",
              to_name="Jonas Weber", to_iban="DE02 1203 0000 0000 2020 51",
              ref="Miete November", addr="Lindenstraße 12, 10969 Berlin",
              email="lena.hoffmann@example.com", phone="+49 30 1234 5678"),

    styles_h="Acht Arten zu hängen.",
    styles_p="Wähle, woran deine Bildschirmfotos hängen. Alles andere funktioniert überall gleich.",
    styles={
        "Clothesline": "Schiefe Bilder, die an Klammern schaukeln.",
        "Glass shelf": "Aufrecht auf einem Regal aus Liquid Glass, wie das Dock.",
        "Island": "Schwarz, von oben herab, wie eine breit gewordene Notch.",
        "Card stack": "Ein Stapel am rechten Rand, der sich auffächert, wenn du hingehst, mit der Anzahl obendrauf.",
        "Wire": "Gerade an einem gespannten Draht, still an ihren Klammern.",
        "Floating": "Allein in einer Reihe, ohne etwas dahinter.",
        "Filmstrip": "Bilder auf einem dunklen Streifen, mit Löchern an beiden Rändern.",
        "Fan": "Im Bogen von der Mitte aus, wie Karten in der Hand.",
    },

    design_h="Nichts verlässt deinen Mac.",
    design_points=["Kein Konto.", "Keine Werbung.", "Keine Analyse."],
    design_p="Text lesen, verdecken, übersetzen und beschreiben passiert auf deinem Mac, mit Apples eigenen Frameworks. Nichts wird hochgeladen, außer du willst es: Link kopieren schickt das eine Bild, und Synchronisieren mit deinem iPhone schickt verdeckte Kopien über dein eigenes iCloud.",
    design_link="Datenschutzerklärung lesen",

    close_h="Häng dein erstes Bildschirmfoto auf.",
    close_note="Kostenlos · ab macOS 14 · Apple Silicon und Intel · 13 Sprachen · Von Apple signiert und beglaubigt",

    footer_made=f"Gemacht von {MAKER}.",
    footer_based="Basiert auf Tendedero von Alejandro Buján, unter der MIT-Lizenz.",
    footer_tm="Mac und macOS sind Marken der Apple Inc.",
    footer_source="Quellcode",
    footer_contact="Kontakt",

    updated_label="Stand",
    updated="28. November 2026",
    legal_updated="28. November 2026",

    # A soft hyphen: on a phone the long word breaks there instead of being cut.
    privacy_title="Datenschutz\u00aderklärung",
    privacy_short_h="Kurz gesagt",
    privacy_short="Snapfly erhebt keine personenbezogenen Daten. Die App arbeitet vollständig auf deinem Mac; von sich aus fragt sie nur für den Zeitstempel eine Atomuhr nach der Uhrzeit und, schaltest du den Zeitnachweis ein, nach einem signierten Zeitstempel auf den Fingerabdruck einer Aufnahme, nie nach der Aufnahme selbst. Richtest du den KI-Assistenten mit deinem eigenen Schlüssel ein, geht ein verdecktes Bildschirmfoto nur dann an Claude oder ChatGPT, wenn du es willst. Mit „Link kopieren“ liegt eine verdeckte Datei sieben Tage lang hinter einem Link, dann wird sie gelöscht. Schaltest du Synchronisieren ein, gehen verdeckte Kopien über dein eigenes iCloud an dein iPhone. Diese Website setzt keine Cookies und nutzt keine Analyse.",
    privacy=[
        ("Verantwortlich",
         f"""<p>Snapfly wird von {MAKER} entwickelt. Bei Fragen zum Datenschutz schreib an <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>"""),
        ("Die App Snapfly",
         """<ul>
<li><strong>Es werden keine Daten erhoben.</strong> Snapfly hat kein Konto, keine Analyse, keine Werbung und kein Tracking. Die App sendet weder deine Bildschirmfotos noch deren Text noch irgendetwas über dich an uns oder an Dritte.</li>
<li><strong>Von sich aus verlässt nichts deinen Mac.</strong> Texterkennung, das Verdecken privater Angaben, die Suche, das Übersetzen und Beschreiben laufen auf deinem Mac, mit Apples Frameworks.</li>
<li><strong>Der Zeitstempel.</strong> Solange „Datum und Uhrzeit stempeln“ eingeschaltet ist, fragt Snapfly für jedes neue Bildschirmfoto die Atomuhr der PTB, der Physikalisch-Technischen Bundesanstalt (ptbtime1.ptb.de), nach der genauen Uhrzeit – so, wie sich eine Uhr stellt (NTP). Nur diese Frage geht hinaus, ohne Daten über dich oder deine Bildschirmfotos. Sind Stempel und Zeitnachweis aus und ist kein KI-Assistent eingerichtet, verbindet sich die App nie mit dem Internet – außer wenn du „Nach Updates suchen …“ wählst: Dann lädt sie die neueste Version von GitHub und sendet nichts über dich.</li>
<li><strong>Der Zeitnachweis.</strong> Solange „Nachweisen, wann aufgenommen wurde“ eingeschaltet ist und wenn du für eine Aufnahme oder ein Bildschirmfoto „Zeitnachweis sichern …“ wählst, schickt Snapfly den SHA-256-Fingerabdruck der Datei mit einer Zufallszahl an den Zeitstempeldienst von Sectigo (Europe) SL (timestamp.sectigo.com) – antwortet er nicht, an den öffentlichen von Sectigo oder an Free TSA (freetsa.org) – und bekommt einen signierten Zeitstempel zurück. Der Fingerabdruck ist ein kurzer Code, der aus der Datei berechnet wird; aus ihm lässt sich die Datei nicht wiederherstellen, und die Datei selbst, ihr Name und alles über dich bleiben auf deinem Mac.</li>
<li><strong>Der KI-Assistent, nur wenn du ihn einrichtest.</strong> Unter Einstellungen › KI-Assistent kannst du Snapfly deinen eigenen API-Schlüssel für Claude (Anthropic) oder ChatGPT (OpenAI) geben. Er bleibt im Schlüsselbund deines Macs. Wenn du ihn sicherst, den Bereich öffnest oder „Erneut prüfen“ wählst, fragt Snapfly mit dem Schlüssel bei Anthropic oder OpenAI nach der Liste der Modelle, die er nutzen darf, um zu sehen, ob er funktioniert; sonst geht dabei nichts mit. Nur wenn du für ein Bildschirmfoto „Antwort schreiben“, „Erklären“ oder „Bestelldetails“ wählst, schickt Snapfly dieses Bildschirmfoto, mit den privaten Angaben verdeckt wie für einen KI-Chat, und was du dazu schreibst, direkt von deinem Mac an Anthropic oder OpenAI. Schaltest du unter Datenschutz „Mehr finden mit Claude“ (oder ChatGPT) ein, gehen auch die Wörter jedes Bildschirmfotos dorthin, damit übersehene private Angaben verdeckt werden; das ist aus, bis du es einschaltest. Auf dem iPhone richtest du ihn unter Mehr › KI-Assistent ein; der Schlüssel bleibt im Schlüsselbund des iPhones, und nur wenn du in „Bild schützen“ auf „Erklären“ tippst, gehen die geschützte Kopie dieses Bildes, nie das Original, und deine Fragen dazu direkt an Anthropic oder OpenAI. Schaltest du dort „Mehr finden mit Claude“ (oder ChatGPT) ein, gehen auch die Wörter jedes Bildschirmfotos und Fotos, das du schützt, dorthin, nie die Wörter gescannter Seiten oder von PDF-Projekten: Die werden nur auf dem iPhone abgedeckt. Anfragen an OpenAI bitten darum, sie nicht für einen späteren Abruf zu speichern. Was der Anbieter damit macht, regeln seine Datenschutzrichtlinie und dein Konto dort, über das er jede Anfrage abrechnet. Nichts davon geht an uns.</li>
<li><strong>Deine eigenen Angaben, nur wenn du sie einträgst.</strong> Unter „Immer verbergen“ auf dem Mac und dem iPhone kannst du deinen Namen, deine Adresse, Bankkarten und Bankkonten eintragen, damit Snapfly sie verdeckt, auch in anderen Schreibweisen. Sie bleiben im Schlüsselbund des Macs oder iPhones, auf dem du sie einträgst, nur dort und nie in iCloud; ein Backup des iPhones enthält sie nur versiegelt für genau dieses iPhone, kein anderes Gerät kann sie öffnen. Die Einstellungen zeigen die Nummer einer Karte oder eines Kontos nur mit ihren letzten vier Ziffern. Sie werden nie gesendet und nie protokolliert, und bevor die Wörter eines Bildschirmfotos an den KI-Assistenten gehen, wenn „Mehr finden mit Claude“ (oder ChatGPT) eingeschaltet ist, sind alle deine Angaben darin verdeckt, ebenso, was deine eigenen Regeln verdecken.</li>
<li><strong>Links, nur wenn du „Link kopieren“ wählst.</strong> Dann lädt Snapfly genau dieses Foto hoch, so wie es die Leine verlässt, mit verdeckten privaten Angaben, oder diese Aufnahme oder dieses PDF, zu Snapflys Linkdienst bei Cloudflare (Cloudflare R2, im Konto des Entwicklers), und kopiert den Link. Wer den Link hat, sieht die Datei sieben Tage lang; danach wird sie endgültig gelöscht, mit „Link löschen“ schon früher. Zeigt eine Chat-App den Link mit einem kleinen Bild, holt sie dieses Bild selbst und behält vielleicht eine eigene Kopie, wie sie auch Gesendetes behält; die kann Snapfly nicht löschen. Kein Name, kein Konto und keine Adresse wird dazu gespeichert; deine IP-Adresse sieht der Dienst nur, um zu viele Uploads auf einmal abzuwehren, und speichert sie nicht, und er zählt, wie viel alle zusammen an einem Tag hochladen, um eine Grenze zu halten. Die Links, die du erstellt hast, bleiben samt dem Schlüssel zum Löschen auf deinem Mac.</li>
<li><strong>Synchronisieren mit dem iPhone, nur wenn du es einschaltest.</strong> Schaltest du das Synchronisieren auf dem Mac unter Einstellungen › Synchronisieren und auf dem iPhone unter Mehr › Mac und iCloud ein, gleicht Snapfly beide über dein eigenes iCloud ab, in der privaten Datenbank deines Apple-Accounts, die nur deine dort angemeldeten Geräte lesen können. Es geht die Kopie, die die Leine verlässt, mit verdeckten privaten Angaben, eine kleine Vorschau davon und Angaben dazu: Name, Aufnahmezeit und welche Arten von Angaben verdeckt sind, nie die verdeckten Wörter. Originale gehen nur, wenn du „Auch Originale“ wählst, und nur die ab dann aufgenommenen. Der Inhalt jedes Eintrags ist mit deinen iCloud-Schlüsseln verschlüsselt; die Bilder verschlüsselt Apple in iCloud, Ende-zu-Ende nur, wenn du den erweiterten Datenschutz für iCloud eingeschaltet hast. Nichts davon geht an uns oder über einen Server von Snapfly. Schaltest du es aus, geht nichts mehr; was in iCloud liegt, bleibt, bis du die Daten von Snapfly in deinen iCloud-Einstellungen entfernst.</li>
<li><strong>Verbinden mit Code, für einen anderen Apple Account.</strong> Gibt ein iPhone mit einem anderen Apple Account den Code ein, den dein Mac unter Einstellungen › Synchronisieren › „Code zeigen …“ anzeigt (alle 30 Sekunden ein neuer), und sagst du auf dem Mac Ja, teilt dein Mac seine synchronisierten Bildschirmfotos über iCloud nur mit diesem Account. Das iPhone sieht dann, was dein Mac synchronisiert, und was es sendet, hängt auf deiner Leine. Zum Verbinden liegen für etwa eine Minute kurze, mit dem Code versiegelte Notizen in Snapflys öffentlicher iCloud-Datenbank: die Namen der Geräte und eine iCloud-Kennung, die niemanden nennt. „Trennen …“ auf dem Mac nimmt den Account wieder aus der Freigabe.</li>
<li><strong>Deine Dateien.</strong> Snapfly liest die Bildschirmfotos in den Ordnern, die du freigibst, in der Mac App Store-Ausgabe außerdem den Ordner „Snapfly“ in „Bilder“, und die Fotos und PDFs, die du der App selbst gibst. Die App kopiert, sendet, verschiebt oder löscht ein Bildschirmfoto nur, wenn du es willst, oder – wenn du die Einstellung eingeschaltet lässt – nachdem du es in einen Chat gesendet hast. Ein Foto oder PDF, das du ihr gibst, bleibt unverändert, wo es ist. Was die Leine verlässt, ist eine Kopie: ein Foto ohne Aufnahmeort und Kameradaten, ein PDF Seite für Seite neu gezeichnet, mit den gewählten Angaben abgedeckt. „Dateien verdecken“ macht dasselbe mit vielen Dateien auf einmal und sichert jede Kopie in einem neuen Ordner, den du wählst; gelesen wird auf deinem Mac, außer „Mehr finden mit Claude“ oder ChatGPT ist unter Datenschutz eingeschaltet, dann gehen die Wörter jeder Datei dorthin.</li>
<li><strong>Kopierte Bilder.</strong> Wenn du „Kopierte Bilder aufhängen“ einschaltest, sieht sich Snapfly Bilder an, die du kopierst, um sie an die Leine zu hängen. Was zusammen mit Text oder einer Datei kopiert wurde und was ein Passwortmanager als privat markiert, bleibt unberührt.</li>
<li><strong>Die Berechtigung für Bedienungshilfen</strong> erlaubt der Senden-Taste, ein Bildschirmfoto in die App einzusetzen, die du gerade benutzt, indem sie dort ⌘V drückt. Beim Aufnehmen fragt die intelligente Auswahl damit die App unter dem Zeiger, wo dort ein Bild oder eine Taste liegt, um es zu umranden: nur die Lage, nichts davon verlässt deinen Mac. Beim Aufnehmen einer ganzen Seite scrollt Snapfly damit die Seite und fragt die App, wo einige Dinge darauf liegen, um zu wissen, wie weit jedes Scrollen sie bewegt hat: nur die Lage, nichts davon verlässt deinen Mac. Beim Aufnehmen einer Anleitung fragt Snapfly damit die App, die du anklickst, was dort angeklickt wurde. Ist der Zeitstempel eingeschaltet, fragt Snapfly damit Firefox und einige andere Browser, die sich nicht anders fragen lassen, nach der Adresse der Seite, die ein Bildschirmfoto zeigt. Snapfly nutzt sie für nichts anderes. Du kannst sie jederzeit unter Systemeinstellungen › Datenschutz &amp; Sicherheit › Bedienungshilfen ausschalten.</li>
<li><strong>Die Berechtigung für Bildschirmaufnahme</strong> erlaubt Snapfly, die Bildschirmfotos und Aufnahmen zu machen, um die du bittest – mit ⌃⌥S, der Bildschirmfoto-Taste, „Bildschirm aufnehmen“ oder „Anleitung aufnehmen“. Snapfly nimmt nur auf, wenn du es willst, und was es aufnimmt, bleibt auf deinem Mac.</li>
<li><strong>Anleitungen.</strong> Während du eine Anleitung aufnimmst, macht Snapfly bei jedem Klick ein Bildschirmfoto und fragt die angeklickte App über die Bedienungshilfen, was dort angeklickt wurde: seine Art und seinen Namen, nie, was du tippst. Was du tippst, nimmt Snapfly nicht auf. Die Anleitung und ihre Bildschirmfotos bleiben auf deinem Mac, im eigenen Ordner von Snapfly, die letzten 20, bis du sie löschst. Was du aus einer Anleitung sendest oder sicherst, hat die privaten Angaben verdeckt.</li>
<li><strong>Der Arbeitsbereich, nur wenn du ihn einschaltest.</strong> Unter Einstellungen › Arbeitsbereich kannst du Snapfly Bildschirmfotos in einem Ordner auf deinem Schreibtisch aufbewahren lassen, mit einem Ordner für jede Art. Er bleibt auf deinem Mac und gehört dir: Snapfly liest und schreibt nur in diesem Ordner, bewegt Bildschirmfotos zwischen seinen Ordnern, wenn du es willst, und legt sie nur dann in den Papierkorb, wenn du „In den Papierkorb legen“ oder „Löschen …“ wählst, was vorher fragt. Das Ausschalten oder Entfernen der App löscht nichts. Hält iCloud Drive deinen Schreibtisch, kopiert Apple den Ordner nach iCloud, ob private Angaben verdeckt sind oder nicht; das ist Apples Dienst und deine Entscheidung.</li>
<li><strong>Ton in Bildschirmaufnahmen, nur wenn du ihn wählst.</strong> Unter Einstellungen › Allgemein kannst du Aufnahmen den Ton des Macs, dein Mikrofon oder beides aufnehmen lassen. macOS fragt dich, bevor das Mikrofon zum ersten Mal benutzt wird. Der Ton steckt nur in der Aufnahme, bleibt wie sie auf deinem Mac und geht nirgendwohin.</li>
<li><strong>Untertitel entstehen auf deinem Mac.</strong> Untertitel erstellen in Studio lässt die Spracherkennung von macOS den Ton einer Aufnahme nur auf deinem Mac hören, nie auf einem Server, und macOS fragt dich vorher. Die Untertitel bleiben mit der Aufnahme auf deinem Mac, und nichts wird gesendet.</li>
<li><strong>Browser.</strong> Damit die Senden-Taste nur auf Chat-Websites erscheint, fragt Snapfly den Browser im Vordergrund nach der Adresse der geöffneten Seite, sobald du es erlaubst. Ist der Zeitstempel eingeschaltet, zeigt der Stempel eines neuen Bildschirmfotos auch die ganze Adresse der Seite, die im Browser auf dem Bildschirmfoto offen war, wie ein Nachweis sie braucht, ohne einen darin geschriebenen Benutzernamen oder ein Passwort; und läuft eine Bildschirmaufnahme mit eingeschaltetem Stempel, fragt Snapfly den Browser, den die Aufnahme zeigt (bei einer Aufnahme des ganzen Bildschirms den im Vordergrund), etwa einmal pro Sekunde nach seiner Seite, behält die Seiten bei der Aufnahme auf deinem Mac und zeichnet sie ins Video. In einer Adresse kann eine Suche, eine E-Mail-Adresse oder ein Anmeldelink stehen; der Stempel geht mit jeder Kopie, die die Leine verlässt, und mit ihm die Adresse. Snapfly sendet die Adressen nirgendwohin und liest sonst nichts aus dem Browser.</li>
<li>Einstellungen › Berechtigungen zeigt jede davon, ob sie erlaubt ist und wie du das änderst.</li>
<li><strong>Gelesenes bleibt nur kurz im Arbeitsspeicher.</strong> Damit ein Bildschirmfoto nach einer geänderten Einstellung nicht noch einmal gelesen werden muss, behält Snapfly den gelesenen Text der letzten Bilder im Arbeitsspeicher, nie auf der Festplatte; die iPhone-App vergisst ihn, sobald sie in den Hintergrund geht, außer du schaltest „Schnellere Bildverarbeitung“ ein (unten). Welche Bildschirmfotos du zuletzt geschützt hast, merkt sich die iPhone-App nur über ihre Kennung in Fotos. Wie lange jeder Schritt des Abdeckens dauerte, steht nur als Zahl im Protokoll des Geräts, nie ein gelesenes Wort.</li><li><strong>Scannen und Fotos von Dokumenten auf dem iPhone.</strong> Eine gescannte Seite oder ein Foto einer Seite wird auf dem iPhone gerade gerückt, aufgehellt und geprüft und bleibt nur im Arbeitsspeicher, bis du es sicherst oder teilst. Ein Foto, das du mit „Foto schützen“ wählst, wird nur auf dem iPhone angesehen, um ein fotografiertes Dokument von einem Bildschirmfoto zu unterscheiden, und nur aufbereitet, wenn du auf „Aufbereiten“ tippst. Den Namen für gescannte Seiten schlägt Apple Intelligence auf dem iPhone vor, nur aus den Wörtern außerhalb der Abdeckungen; nichts davon verlässt das iPhone. Der Text der gescannten Seiten (als Text in „Sichern und teilen“ und unter „Text anzeigen“) wird auf dem iPhone von den abgedeckten Seiten gelesen, darum steht nichts darin, was abgedeckt ist: nicht in der Ansicht, nicht in der Suche, nicht in der Übersetzung, nicht im Vorlesen. Vorlesen nutzt die Stimme des iPhones; „Übersetzen“ übergibt den Text an die Übersetzung des Systems, Snapfly sendet selbst nichts. Deine Korrekturen am Text bleiben im Arbeitsspeicher, solange der Scan offen ist; eine TXT- oder CSV-Datei entsteht nur, wenn du sie teilst. Tippst du auf einen KI-Chat wie Claude oder ChatGPT, bekommt er die abgedeckte Kopie, nie das Original, auf Wunsch mit einer Frage; Snapfly hat dafür keinen Schlüssel und sendet selbst nichts, das Gespräch führst du in deiner eigenen App.</li><li><strong>PDF-Projekte bleiben geschützt auf dem iPhone.</strong> Ein PDF-Projekt behält Kopien der Dateien, die du hinzufügst, und die Reihenfolge seiner Seiten im eigenen Speicher von Snapfly auf dem iPhone: mit vollständigem Dateischutz, nicht lesbar, solange das iPhone gesperrt ist, nicht in Backups und nie synchronisiert. Die Dateien selbst werden nie geändert. Das Passwort einer PDF wird bei jedem Öffnen erfragt und nie gespeichert. Löschst du ein Projekt, sind seine Kopien weg. Mit Abdeckung ist jede Seite des gesicherten PDFs ein Bild, ihre privaten Angaben abgedeckt und ihr Text von der abgedeckten Seite gelesen. Was du auf einer Seite von Hand abdeckst, bleibt beim Projekt, nur wo es liegt, nie ein Wort, und ist in jeder Kopie davon abgedeckt.</li>
<li><strong>Schnellere Bildverarbeitung auf dem iPhone, nur wenn du sie einschaltest.</strong> Sie ist aus, bis du sie in den Einstellungen einschaltest, nach einer Seite, die erklärt, was sie tut; dass Snapfly deine Fotos sehen darf, ist noch kein Ja dazu. Dann liest das iPhone deine Bilder aus den letzten 60 Tagen vorab: nur Bildschirmfotos, alle freigegebenen Fotos oder nur Fotos, die du auswählst. Die gelesenen Wörter, wo sie stehen und welche Arten von Angaben sie enthalten, bleiben allein auf dem iPhone, im eigenen Ordner von Snapfly, gesperrt, solange das iPhone gesperrt ist, und nicht in Backups. Nichts davon wird irgendwohin gesendet, und Fotos, die nur in iCloud liegen, werden dafür nicht geladen. „Pausieren“ hält sie an, „Lokalen Index löschen“ löscht alles Vorbereitete, und Ausschalten löscht es ebenfalls.</li>
<li><strong>Deine Einstellungen</strong>, etwa der Stil der Leine und was verdeckt wird, werden nur auf deinem Mac gespeichert.</li>
</ul>"""),
        ("Dienste von Apple",
         """<p>„Text übersetzen“ nutzt Apples Übersetzung auf deinem Mac; macOS lädt dafür eventuell Sprachdateien von Apple. „Beschreiben“ und „Bereich verdecken“, wenn du in einem Satz sagst, was verdeckt wird, nutzen Apple Intelligence auf deinem Mac. Wenn du Snapfly aus dem Mac App Store oder über TestFlight lädst, verarbeitet Apple das nach seiner eigenen Datenschutzrichtlinie. Wenn du zugestimmt hast, Analysedaten mit App-Entwicklern zu teilen, kann Apple uns anonyme Absturzberichte und Nutzungsstatistiken geben, die wir nur zur Fehlerbehebung verwenden. Siehe die <a href="https://www.apple.com/de/legal/privacy/">Datenschutzrichtlinie von Apple</a>.</p>"""),
        ("Snapfly Pro",
         """<p>Snapfly Pro, das optionale Abonnement, kaufst du in der App über Apples App Store. Apple verarbeitet die Zahlung und deinen Apple Account nach seiner eigenen Datenschutzrichtlinie. Von Apple erhalten wir weder deinen Namen noch deine E-Mail-Adresse noch Zahlungsdaten, nur Apples Verkaufs- und Abonnementberichte. Sie zeigen Zahlen wie die Käufe nach Land und Produkt, aber nicht, wer gekauft hat. Um zu wissen, ob Pro freigeschaltet ist, fragt Snapfly aus dem App Store den App Store auf deinem Gerät, ob ein Abonnement aktiv ist, und der App Store kann das bei Apple prüfen. Snapfly speichert nur die Antwort, auf dem Gerät, und sendet nichts davon an uns.</p>"""),
        ("Diese Website",
         """<p>Diese Website wird bei GitHub Pages gehostet, einem Dienst der GitHub, Inc. in den USA. Beim Besuch erhalten die Server von GitHub technische Daten wie deine IP-Adresse und deinen Browser, und GitHub protokolliert sie, um den Dienst sicher zu betreiben. Wir haben keinen Zugriff auf diese Protokolle. Rechtsgrundlage ist unser berechtigtes Interesse, diese Website sicher anzubieten (Art. 6 Abs. 1 lit. f DSGVO). Siehe das <a href="https://docs.github.com/de/site-policy/privacy-policies/github-general-privacy-statement">Datenschutz-Statement von GitHub</a>.</p>
<p>Die Website setzt keine Cookies, lädt nichts von anderen Diensten und nutzt keine Analyse. Wenn du eine Sprache wählst, merkt sich dein Browser das in seinem lokalen Speicher. Das verlässt dein Gerät nie.</p>"""),
        ("E-Mail",
         """<p>Wenn du uns schreibst, nutzen wir deine E-Mail-Adresse und deine Nachricht nur, um dir zu antworten, und löschen sie, sobald sie nicht mehr gebraucht werden (Art. 6 Abs. 1 lit. b und f DSGVO).</p>"""),
        ("Kinder",
         """<p>Snapfly erhebt von niemandem Daten, auch nicht von Kindern.</p>"""),
        ("Deine Rechte",
         """<p>Nach der DSGVO hast du das Recht auf Auskunft, Berichtigung und Löschung deiner Daten, auf Einschränkung der Verarbeitung, auf Widerspruch und auf Datenübertragbarkeit. Außerdem kannst du dich bei einer Datenschutz-Aufsichtsbehörde beschweren. Da Snapfly keine Daten über dich hat, betrifft dich das selten, aber du kannst uns jederzeit schreiben.</p>"""),
        ("Änderungen",
         """<p>Wenn sich diese Erklärung ändert, aktualisieren wir diese Seite und das Datum oben.</p>"""),
    ],

    # Soft hyphens, as in the privacy policy's title.
    terms_title="Allgemeine Geschäfts\u00adbedingungen",
    terms_short="Snapfly ist kostenlos. Snapfly Pro ist ein optionales Abonnement, das Apple über den App Store verkauft. Das Verdecken privater Angaben gehört nie zu Pro.",
    terms=[
        ("1. Geltungsbereich und Anbieter",
         f"""<p>Diese Geschäftsbedingungen gelten für die Apps Snapfly für Mac und iPhone und für das Abonnement Snapfly Pro. Anbieter der Apps ist {MAKER} („wir“). Du erreichst uns unter <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>"""),
        ("2. Snapfly ist kostenlos",
         """<p>Snapfly ist kostenlos und funktioniert ohne Konto. Du bekommst die App auf dieser Website oder im App Store.</p>"""),
        ("3. Snapfly Pro",
         f"""<p>Snapfly Pro ist ein optionales Abonnement, das sich automatisch verlängert, monatlich oder jährlich. Du schließt es in der App über den App Store ab. Verkäufer ist für Kundinnen und Kunden in der Europäischen Union die Apple Distribution International Ltd. („Apple“); für den Kauf gelten die <a href="{APPLE_TERMS_DE}">Bedingungen der Apple Mediendienste</a> in der Fassung für dein Land.</p>
<p>Preis und Laufzeit zeigt dir die App, bevor du abonnierst, und Apples Kaufdialog zeigt sie noch einmal. Der Vertrag mit Apple kommt zustande, wenn du den Kauf in diesem Dialog bestätigst. Apple rechnet ab und zieht die Zahlung ein. Ein Abonnement schaltet Pro in Snapfly aus dem App Store auf dem Mac und auf dem iPhone frei, wenn beide mit demselben Apple Account angemeldet sind.</p>
<p>Bis Pro beginnt, sind alle Funktionen kostenlos. Benutzt du Snapfly auf einem Mac oder iPhone schon, bevor Pro beginnt, bleiben dort danach alle Funktionen freigeschaltet, auch ohne Pro. Das Verdecken privater Angaben gehört nie zu Pro.</p>"""),
        ("4. Verlängerung und Kündigung",
         f"""<p>Das Abonnement verlängert sich automatisch um denselben Zeitraum zum angezeigten Preis, wenn du es nicht spätestens 24\u00a0Stunden vor Ende des laufenden Zeitraums kündigst. Bietet die App eine kostenlose Testphase an, geht diese ebenso in ein bezahltes Abonnement über, wenn du nicht spätestens 24\u00a0Stunden vor ihrem Ende kündigst. Kündigen kannst du jederzeit in deinem Apple Account unter <a href="{APPLE_SUBSCRIPTIONS}">Abonnements</a>. Das Abonnement endet dann mit Ablauf der bezahlten Laufzeit.</p>
<p>Steigt der Preis, teilt Apple dir das mindestens 30\u00a0Tage vorher per E-Mail mit. Bist du nicht einverstanden, kannst du kostenlos kündigen, bevor der neue Preis gilt. Wo deine Zustimmung nötig ist, bittet Apple dich darum; ohne sie endet das Abonnement, bevor der neue Preis gilt.</p>"""),
        ("5. Widerruf",
         """<p>Als Verbraucherin oder Verbraucher kannst du den Kauf von Snapfly Pro innerhalb von 14\u00a0Tagen widerrufen. Wie das geht, auch online, und wann das Widerrufsrecht vorzeitig erlischt, steht in der <a href="withdrawal.html">Widerrufsbelehrung</a>.</p>"""),
        ("6. Lizenz",
         f"""<p>Für Snapfly aus dem App Store gilt Apples <a href="{APPLE_EULA}">Endnutzer-Lizenzvertrag für lizenzierte Anwendungen</a> (Standard-EULA), zusammen mit diesen Bedingungen. Der Quellcode von Snapfly ist auf <a href="{REPO}">GitHub</a> öffentlich; seine Lizenz steht dort in der Datei LICENSE.</p>"""),
        ("7. Was wir versprechen können",
         """<p>Wir entwickeln Snapfly mit Sorgfalt, können aber nicht versprechen, dass die App fehlerfrei oder immer verfügbar ist. Snapfly entwickelt sich weiter, daher können sich Funktionen ändern. Welche Funktionen Pro hinzufügt, steht in der App. Deine gesetzlichen Rechte bleiben unberührt.</p>"""),
        ("8. Haftung",
         """<p>Wir haften unbeschränkt bei Vorsatz und grober Fahrlässigkeit, bei der Verletzung des Lebens, des Körpers oder der Gesundheit, nach dem Produkthaftungsgesetz und soweit wir eine Garantie übernommen haben.</p>
<p>Bei leichter Fahrlässigkeit haften wir nur, wenn wir eine wesentliche Vertragspflicht verletzen, also eine Pflicht, die den Vertrag erst möglich macht und auf deren Erfüllung du regelmäßig vertrauen darfst. Dann ist unsere Haftung auf den Schaden begrenzt, der für einen solchen Vertrag typisch und vorhersehbar ist.</p>
<p>Im Übrigen ist unsere Haftung ausgeschlossen.</p>"""),
        ("9. Datenschutz",
         """<p>Wie Snapfly mit Daten umgeht, steht in der <a href="privacy.html">Datenschutzerklärung</a>.</p>"""),
        ("10. Anwendbares Recht und Streitbeilegung",
         """<p>Es gilt deutsches Recht. Als Verbraucherin oder Verbraucher behältst du den Schutz der zwingenden Vorschriften des Staates, in dem du deinen gewöhnlichen Aufenthalt hast.</p>
<p>Wir sind weder verpflichtet noch bereit, an einem Streitbeilegungsverfahren vor einer Verbraucherschlichtungsstelle teilzunehmen.</p>"""),
        ("11. Änderungen",
         """<p>Es gilt die Fassung auf dieser Seite ab dem oben genannten Stand. Ändern sich diese Bedingungen zu deinem Nachteil, gilt das für ein laufendes Abonnement erst, wenn du zustimmst.</p>"""),
    ],

    withdrawal_title="Widerrufs\u00adbelehrung",
    withdrawal_short="Snapfly Pro wird von Apple verkauft. Du kannst den Kauf innerhalb von 14\u00a0Tagen widerrufen, online bei Apple und ohne Angabe von Gründen. Kündigen kannst du das Abonnement jederzeit.",
    withdrawal_button="Vertrag widerrufen",
    withdrawal_cancel="Verträge hier kündigen",
    withdrawal=[
        ("1. Wer Snapfly Pro verkauft",
         f"""<p>Für Kundinnen und Kunden in der Europäischen Union verkauft die Apple Distribution International Ltd. („Apple“) Snapfly Pro als eingetragener Händler. {MAKER} stellt die App bereit. Für den Kauf gelten die <a href="{APPLE_TERMS_DE}">Bedingungen der Apple Mediendienste</a> in der Fassung für dein Land. Diese Seite gibt wieder, was sie zu Widerruf und Kündigung sagen; weichen beide voneinander ab, gelten Apples Bedingungen.</p>"""),
        ("2. Dein Widerrufsrecht",
         """<p>Du kannst den Kauf innerhalb von 14\u00a0Tagen nach Erhalt der Rechnung von Apple ohne Angabe von Gründen widerrufen. Bei einem Abonnement gilt das für den ersten Abschluss, nicht für die Verlängerungen. Zur Wahrung der Frist genügt es, dass du den Widerruf vor ihrem Ablauf absendest.</p>"""),
        ("3. Online widerrufen",
         """<p>Apple bietet dafür eine Widerrufsfunktion online an:</p>
<ol>
<li>Wähle oben „Vertrag widerrufen“ oder in der App dieselbe Taste auf dem Bildschirm Snapfly Pro und melde dich mit deinem Apple Account an.</li>
<li>Wähle in der Kaufhistorie den Kauf von Snapfly Pro und dann „Transaktion widerrufen“.</li>
<li>Wähle „Weiter“ und dann „Bestätigen“.</li>
<li>Apple schickt dir unverzüglich eine Empfangsbestätigung per E-Mail, mit dem Inhalt deines Widerrufs sowie Datum und Uhrzeit seines Eingangs.</li>
</ol>"""),
        ("4. Andere Wege zum Widerruf",
         f"""<p>Du kannst auch widerrufen, indem du Apple eine eindeutige Erklärung deines Entschlusses schickst, per Brief oder per E-Mail, an:</p>
<p>{ADI_LINES}</p>
<p>Dafür kannst du das folgende Muster-Widerrufsformular verwenden; vorgeschrieben ist es nicht.</p>
<blockquote>
<p><strong>Muster-Widerrufsformular</strong></p>
<p>(Wenn du den Vertrag widerrufen willst, dann fülle bitte dieses Formular aus und sende es zurück.)</p>
<ul>
<li>An {ADI_ONE_LINE}:</li>
<li>Hiermit widerrufe(n) ich/wir (*) den von mir/uns (*) abgeschlossenen Vertrag über die Erbringung der folgenden Dienstleistung: Snapfly Pro, Bestellnummer [aus der Rechnung von Apple]</li>
<li>Bestellt am (*)/erhalten am (*)</li>
<li>Name des/der Verbraucher(s)</li>
<li>Anschrift des/der Verbraucher(s)</li>
<li>E-Mail-Adresse des Apple Accounts</li>
<li>Unterschrift des/der Verbraucher(s) (nur bei Mitteilung auf Papier)</li>
<li>Datum</li>
</ul>
<p>(*) Unzutreffendes streichen.</p>
</blockquote>"""),
        ("5. Folgen des Widerrufs",
         """<p>Apple erstattet dir deine Zahlung innerhalb von 14\u00a0Tagen, nachdem dein Widerruf eingegangen ist. Apple nutzt dafür dasselbe Zahlungsmittel wie beim Kauf, und die Erstattung kostet dich nichts.</p>"""),
        ("6. Wann das Widerrufsrecht vorzeitig erlischt",
         """<p>Nach Apples Bedingungen kannst du nicht mehr widerrufen, sobald die Lieferung mit deiner ausdrücklichen Zustimmung begonnen hat und du zur Kenntnis genommen hast, dass du dadurch dein Widerrufsrecht verlierst.</p>"""),
        ("7. Ein Abonnement kündigen",
         f"""<p>Kündigen kannst du jederzeit in deinem Apple Account unter <a href="{APPLE_SUBSCRIPTIONS}">Abonnements</a>. Das Abonnement endet dann mit Ablauf der bezahlten Laufzeit. Ist dein Heimatland Deutschland, hast du nach <a href="{APPLE_TERMS_DE}">Apples Bedingungen für Deutschland</a> außerdem das Recht, Abonnements jederzeit mit sofortiger Wirkung zu kündigen und eine anteilige Rückerstattung zu erhalten. Wende dich dafür an den Apple Support oder ruf 0800\u00a06645\u00a0451 an. Wie du kündigst, erklärt Apple unter <a href="https://support.apple.com/de-de/118428">Ein Abonnement von Apple kündigen</a>.</p>"""),
        ("8. Fragen",
         f"""<p>Hast du Fragen zu Snapfly Pro, schreib an <a href="mailto:{EMAIL}">{EMAIL}</a>. Den Widerruf selbst richtest du an Apple, wie oben beschrieben.</p>"""),
    ],

    support_title="Support",
    support_intro="Fragen, Probleme oder Ideen? Schreib uns auf Deutsch, Englisch oder Arabisch.",
    support_mail="E-Mail schreiben",
    support_subject="Snapfly",
    faq_h="Fragen und Antworten",
    faq=[
        ("Wie installiere ich Snapfly?",
         """<p>Lade Snapfly.zip, öffne die Datei und zieh Snapfly in deinen Ordner „Programme“. Snapfly ist von Apple signiert und beglaubigt und öffnet sich wie jede andere App. Snapfly lebt in der Menüleiste und hat kein Symbol im Dock.</p>"""),
        ("Wie kommen meine Bildschirmfotos an die Leine?",
         """<p>Beim ersten Öffnen bietet Snapfly an, deine Bildschirmfotos zu übernehmen. Wähl „Einschalten“, und jedes Bildschirmfoto hängt an der Leine statt auf deinem Schreibtisch. Du kannst das jederzeit mit „Bildschirmfotos übernehmen“ im Menü von Snapfly in der Menüleiste ändern.</p>
<p>In der Mac App Store-Ausgabe öffnest du die App „Bildschirmfoto“, klickst auf „Optionen“, wählst „Anderer Ort“ und dann den Ordner „Snapfly“ in „Bilder“.</p>"""),
        ("Wie hole ich die Leine herunter?",
         """<p>Lass den Zeiger am oberen Bildschirmrand in der Menüleiste ruhen, und die Leine gleitet herunter. Oder drück <span class='chord'><kbd>⌃</kbd><kbd>⌥</kbd><kbd>T</kbd></span>. Geh weg, und sie verschwindet wieder.</p>"""),
        ("Wie mache ich ein Bildschirmfoto mit Snapfly?",
         """<p>Drück <span class='chord'><kbd>⌃</kbd><kbd>⌥</kbd><kbd>S</kbd></span> oder klick auf die Bildschirmfoto-Taste am Bildschirmrand. Dann zieh über einen Bereich, klick auf ein Fenster oder drück Return für den ganzen Bildschirm. Es hängt sofort an der Leine. Beim ersten Mal bittet macOS dich, Snapfly die Bildschirmaufnahme zu erlauben.</p>
<p>Für ein Menü, das beim Klicken zugeht, wähl im Menü von Snapfly in der Menüleiste „Bildschirmfoto mit Timer“ und die Sekunden. Öffne dann das Menü, bevor der Countdown endet.</p>"""),
        ("Wie nehme ich den Bildschirm auf?",
         """<p>Wähl „Bildschirm aufnehmen“ im Menü von Snapfly in der Menüleiste oder drück <span class='chord'><kbd>⌃</kbd><kbd>⌥</kbd><kbd>R</kbd></span>. Zieh über einen Bereich oder klick auf ein Fenster. Zum Beenden klickst du auf die rote Taste unten auf dem Bildschirm. Die Aufnahme hängt an der Leine; halt sie gedrückt und wähl „GIF erstellen“, um ein GIF daraus zu machen.</p>"""),
        ("Kann ich eine Nachricht mit den Bildern senden?",
         """<p>Halt die Senden-Taste über dem Chat gedrückt oder klick mit rechts darauf und wähl „Mit Nachricht senden …“. Schreib deine Nachricht und drück Return: Erst kommen die Bilder, dann deine Worte.</p>"""),
        ("Wie ändere ich die Reihenfolge an der Leine?",
         """<p>Zieh ein Bildschirmfoto an der Leine nach links oder rechts. „Alle senden“ und „Alle kopieren“ behalten diese Reihenfolge. Mit VoiceOver nutzt du „Nach vorne“ und „Nach hinten“.</p>"""),
        ("Wie sende ich ein Bildschirmfoto in einen Chat?",
         """<p>Klick in das Nachrichtenfeld des Chats und dann auf den Papierflieger eines Bildschirmfotos. Oder drück <span class='chord'><kbd>⌃</kbd><kbd>⌥</kbd><kbd>V</kbd></span>, um das neueste zu senden. Um mehrere auf einmal zu senden, klick sie vorher mit ⌘ an.</p>"""),
        ("Die Senden-Taste zeigt „Noch nicht erlaubt“.",
         """<p>Beim Senden drückt Snapfly für dich ⌘V, und dafür fragt macOS nach der Berechtigung für Bedienungshilfen. Einstellungen › Berechtigungen in Snapfly zeigt jede Berechtigung, die es nutzt, ob sie erlaubt ist, und eine Taste, um sie zu erlauben.</p>
<ol>
<li>Öffne Systemeinstellungen › Datenschutz &amp; Sicherheit › Bedienungshilfen.</li>
<li>Steht Snapfly in der Liste, schalte es ein.</li>
<li>Wenn nicht, klick auf +, wähl Snapfly in „Programme“, klick auf „Öffnen“ und schalte es ein.</li>
<li>Beende Snapfly und öffne es wieder.</li>
</ol>"""),
        ("Wie erstelle ich ein PDF?",
         """<p>Halt ein Bildschirmfoto gedrückt oder klick mit rechts darauf und wähl „PDF erstellen“. Für mehrere Bildschirmfotos in einem PDF klickst du sie vorher mit ⌘ an und dann auf die PDF-Taste am Schild am Ende der Leine. Eine ganze Webseite kommt auf Blätter in A4 oder US Letter, scharf und zwischen zwei Zeilen geteilt: Wähl in der Menüleiste „Ganze Seite als PDF aufnehmen“, dann hängt das PDF versandbereit an der Leine, sobald die Seite aufgenommen ist.</p>"""),
        ("Wie verdecke ich private Angaben?",
         """<p>Öffne Einstellungen › Datenschutz und wähle, was verdeckt werden soll. Um etwas zu verdecken, das übersehen wurde, halt das Bildschirmfoto gedrückt und wähl „Bereich verdecken …“. Dann zieh darüber oder sag, was verdeckt wird, etwa „alles außer Betrag und Datum“.</p>"""),
        ("Auf welchen Macs läuft Snapfly?",
         """<p>Ab macOS 14 Sonoma, auf Apple Silicon und Intel. „Text übersetzen“ braucht macOS 15. „Beschreiben“ schreibt mit Apple Intelligence, wenn dein Mac es hat, und nimmt sonst den Titel des Bildschirmfotos.</p>"""),
        ("Wie deinstalliere ich Snapfly?",
         """<p>Beende Snapfly über sein Menü in der Menüleiste und zieh es dann aus „Programme“ in den Papierkorb. Bildschirmfotos, die du behalten hast, bleiben, wo du sie gespeichert hast.</p>"""),
        ("Etwas anderes funktioniert nicht.",
         f"""<p>Schreib an <a href="mailto:{EMAIL}">{EMAIL}</a> mit deiner macOS-Version und was passiert ist. Ein Bildschirmfoto hilft. Du kannst auch <a href="{REPO}/issues">ein Issue auf GitHub öffnen</a>.</p>"""),
    ],

    notfound_title="Seite nicht gefunden",
    notfound_p="Diese Seite hängt nicht an der Leine.",
    notfound_link="Zur Startseite",
)

TEXT["ar"] = dict(
    dir="rtl",
    title_home="Snapfly: لقطات الشاشة، على بُعد نقرة من أي دردشة",
    desc_home="يعلّق Snapfly كل لقطة شاشة على حبل في أعلى شاشة جهاز Mac، جاهزة للنسخ أو الإرسال إلى أي دردشة، والمعلومات الخاصة مغطّاة. مجاني لنظام macOS 14 أو أحدث.",
    title_privacy="سياسة الخصوصية · Snapfly",
    desc_privacy="لا يجمع Snapfly أي بيانات. يعمل بالكامل على جهاز Mac، ولا يسأل الإنترنت من تلقاء نفسه إلا عن الوقت.",
    title_support="الدعم · Snapfly",
    desc_support="مساعدة في استخدام Snapfly، حبل لقطات الشاشة على Mac، وطريقة التواصل معنا.",
    title_terms="شروط الاستخدام · Snapfly",
    desc_terms="شروط استخدام Snapfly واشتراك Snapfly Pro، الذي تبيعه Apple عبر App Store.",
    title_withdrawal="حق الانسحاب من العقد · Snapfly",
    desc_withdrawal="كيف تنسحب من Snapfly Pro خلال 14 يومًا عبر الإنترنت لدى Apple، وكيف تلغي الاشتراك.",
    skip="انتقل إلى المحتوى",
    nav_features="المزايا",
    nav_privacy="الخصوصية",
    nav_support="الدعم",
    nav_terms="الشروط",
    nav_withdrawal="الانسحاب",
    lang_label="اللغة",
    brand_label="سمة الألوان",
    brand_sunset="الغروب الأصلي",
    brand_emerald="الزمرّد البترولي",
    brand_orange="البرتقالي المميّز",
    look_label="التصميم",
    look_airmail="البريد الجوي",
    look_classic="سطح مكتب الماك",
    look_bold="اللون الجريء",
    menu_label="Snapfly",

    hero_sub="كل لقطة شاشة تُعلَّق على حبل في أعلى شاشتك. ونقرة واحدة تنسخها أو ترسلها إلى الدردشة التي تكتب فيها، والأسماء وغيرها من المعلومات الخاصة مغطّاة مسبقًا.",
    cta="تنزيل لجهاز Mac",
    badge_for="حمّله لنظام",
    cta_note="مجاني · macOS 14 أو أحدث · Apple silicon و Intel",
    try_hint="جرّبه: أرسل لقطة بطائرتها الورقية، أو أرسلها كلها بالزر فوق الدردشة. واسحب لقطة لتغيّر الترتيب.",
    chat_title="دردشة",
    chat_in="ممكن ترسل لي فاتورة أمس؟",
    chat_reply="وصلت، شكرًا!",
    chat_reply_all="وصلت كلها، شكرًا!",
    send_all="إرسال الكل",
    send_all_label="إرسال كل اللقطات إلى الدردشة",
    chat_placeholder="رسالة",
    chat_label="نافذة دردشة، التطبيق الذي أمامك",
    send_label="إرسال إلى الدردشة",
    card_names=["فاتورة", "خريطة", "رسم بياني للمبيعات", "تقويم", "صورة غروب"],
    line_label="لقطات شاشة معلّقة على حبل Snapfly",
    refill="لقطات جديدة",

    send_h="كلها إلى الدردشة دفعة واحدة.",
    send_p="يظهر زر إرسال فوق WhatsApp و ChatGPT وكل دردشة أخرى. يلصق لقطاتك كلها في المكان الذي تكتب فيه تمامًا. ولكل لقطة أيضًا طائرتها الورقية، والاختصار <bdi class=\"chord\" dir=\"ltr\"><kbd>⌃</kbd><kbd>⌥</kbd><kbd>V</kbd></bdi> يرسل أحدثها. اضغط على الزر مطوّلًا لتضيف رسالة.",
    keys=["control", "option", ""],
    keys_label="الاختصار Control و Option و V",
    eyebrows=dict(story="كيف يعمل", capture="جرّبه بنفسك", send="الإرسال", desk="بلا فوضى",
                  private="الخصوصية", say="إخفاء جزء", menu="كل المزايا", styles="أشكال الحبل", start="ابدأ الآن"),
    story_h="هكذا تسافر لقطة الشاشة.",
    story_p="تابع لقطة شاشة من لوحة المفاتيح حتى تصل إلى الدردشة.",
    story=[
        ("التقطها.", "اضغط <bdi class=\"chord\" dir=\"ltr\"><kbd>⌃</kbd><kbd>⌥</kbd><kbd>S</kbd></bdi> واسحب فوق ما تحتاجه، أو انقر نافذة."),
        ("تُعلَّق على الحبل.", "ينزل الحبل بها في أعلى شاشتك، ولا يصل شيء إلى سطح المكتب. ونقرة واحدة تنسخها."),
        ("المعلومات الخاصة تُغطّى.", "الأسماء وعناوين البريد الإلكتروني وأرقام الحسابات التي اخترتها تبقى مغطّاة في كل ما يغادر الحبل."),
        ("تطير إلى الدردشة.", "انقر طائرتها الورقية، فتصل إلى حيث كنت تكتب: في WhatsApp أو ChatGPT أو أي دردشة أخرى."),
        ("يختفي الحبل من جديد.", "ما يُرسَل يغادر الحبل، والحبل الفارغ يصعد من جديد. وتصبح شاشتك جاهزة للّقطة التالية."),
    ],

    desk_h="سطح مكتب نظيف أخيرًا.",
    desk_p="لم تعد لقطات الشاشة تصل إلى سطح المكتب، بل تُعلَّق على الحبل فورًا، بلا صورة مصغّرة عائمة ولا انتظار. اسحب واحدة إلى مجلد لتحتفظ بها. والباقي يختفي حين تنتهي.",
    desk_file="لقطة شاشة 2026-10-15 في 9.{m}.{s} ص",
    desk_label="سطح مكتب مليء بملفات لقطات الشاشة، تطير إلى الحبل",
    replay="إعادة التشغيل",

    priv_h="معلوماتك الخاصة تبقى خاصة.",
    stamp_covered="المعلومات الخاصة مغطّاة",
    priv_p="قبل أن تذهب اللقطة إلى ChatGPT أو إلى شخص، يغطّي Snapfly ما تختاره: الأسماء، والعناوين، والبريد الإلكتروني، وأرقام الهواتف، والبطاقات والحسابات البنكية، والمعلومات الصحية. وما تضيفه في «إخفاء دائمًا» يبقى مغطّى دائمًا. يقرأ Snapfly النص على جهازك، ويبقى ملف الصورة نفسه دون تغيير.",
    example="مثال",
    inv=dict(title="فاتورة 2026-1042", date="14 أكتوبر 2026", bill="عنوان الفاتورة",
             name="لينا هوفمان", street="شارع ليندن 12", city="10969 برلين",
             email="lena.hoffmann@example.com", phone="+49 30 1234 5678",
             items=[("مصباح مكتب", "1 × 49,00 €"), ("مجموعة كابلات", "2 × 12,50 €")],
             total="المجموع", total_v="74,00 €", pay="دُفعت بتحويل بنكي",
             iban="IBAN DE89 3704 0044 0532 0130 00"),

    menu_h="اضغط مطوّلًا على لقطة، تجد كل شيء.",
    menu_p="اضغط مطوّلًا على أي لقطة، أو انقرها بالزر الأيمن، لترى كل ما تستطيع فعله بها.",
    menu_hint="أشر إلى أي خيار لترى ما يفعله.",
    chat_app="الدردشة",
    menu_desc={
        "Copy": "ينسخ اللقطة والمعلومات الخاصة مغطّاة، جاهزة للصق بـ ⌘V في أي مكان.",
        "Copy Text": "ينسخ الكلمات التي فيها، مقروءة على جهازك، دون المعلومات الخاصة.",
        "Paste into %@": "يلصقها مباشرة في التطبيق الذي أمامك، حيث كنت تكتب.",
        "Make PDF": "يضع هذه اللقطة، أو كل اللقطات التي اخترتها، في ملف PDF واحد، كل لقطة في صفحة.",
        "Combine into one image": "يدمج اللقطات التي اخترتها في صورة واحدة، بعضها تحت بعض أو جنبًا إلى جنب.",
        "Pin": "يُبقيها على الحبل حين يُنزَل كل شيء آخر.",
        "Translate Text": "يترجم نصها إلى لغتك بترجمة Apple، على جهازك. يحتاج macOS 15 أو أحدث.",
        "Describe": "يكتب سطرًا عمّا تُظهره بـ Apple Intelligence، على جهازك، جاهزًا للإرسال معها.",
        "Quick Look": "نظرة سريعة بالحجم الكامل.",
        "Markup": "ارسم أو اكتب أو قُصّ أو وقّع عليها.",
        "Hide Part…": "اسحب مربعًا فوق أي شيء لم تغطّه التغطية. يبقى مخفيًا في كل ما يغادر الحبل.",
        "Show in Finder": "يُظهر الملف حيث حُفظ.",
        "Discard": "يتخلّص منها.",
    },

    chatbtn_label="إرسال كل اللقطات إلى الدردشة",
    chatbtn_hold="اضغط مطوّلًا لتضيف رسالة",
    caption_reply="ممتاز، شكرًا لك!",

    cap_h="نقرة واحدة، وتصبح على الحبل.",
    cap_p="اضغط <bdi class=\"chord\" dir=\"ltr\"><kbd>⌃</kbd><kbd>⌥</kbd><kbd>S</kbd></bdi> أو انقر زر التصوير عند الحافة. اسحب فوق منطقة، أو انقر نافذة، أو التقط الشاشة كلها، فتُعلَّق على الحبل فورًا. وفيه أيضًا مؤقت وتسجيل للشاشة.",
    desk=dict(
        label="سطح مكتب Mac عليه Snapfly. كل ما فيه يعمل.",
        note="كل شيء هنا يعمل: بالمؤشر أو باللمس أو بلوحة المفاتيح.",
        guide="ابدأ الإرشاد",
        clock="الجمعة 23 أكتوبر  9:41 ص",
        desktop="سطح المكتب", browser="المتصفح", chat="الرسائل", trash="سلة المهملات", dock="Dock",
        close="إغلاق", minimize="تصغير",
        url="flights.example", route="برلين ← لشبونة", when="الجمعة 23 أكتوبر · بالغ واحد",
        sort="الترتيب", sort_items=["السعر", "المدة", "الإقلاع"],
        flights=[("07:10 – 10:50", "3 س 40 د · مباشرة", "89 €", 89, 220, 430),
                 ("09:30 – 13:05", "3 س 35 د · مباشرة", "112 €", 112, 215, 570),
                 ("06:20 – 11:55", "5 س 35 د · توقف واحد", "97 €", 97, 335, 380)],
        cheapest="الأرخص",
        person="لينا", chat_in=["هل وجدت رحلات؟", "أرسل لي لقطة شاشة!"], chat_reply="ممتاز، شكرًا!", field="رسالة",
        line="لقطات على الحبل", shot="لقطة {n}", rec="تسجيل {n}",
        trash_empty="سلة المهملات فارغة.", put_back="إرجاع", empty_trash="إفراغ السلة",
        toast=dict(taken="التُقطت اللقطة", recorded="حُفظ التسجيل", copied="نُسخت", paste="الصق في الرسائل",
                   removed="أُزيلت اللقطة", cleared="أُفرغ الحبل", sent="أُرسلت إلى لينا", closed="أُغلق {app}",
                   restored="أُرجعت", emptied="أُفرغت السلة", timer_off="أُلغي المؤقت",
                   button_off="أُخفي زر التصوير", nothing="لا شيء على الحبل بعد. التقط لقطة أولًا.",
                   undo="تراجع", open="فتح"),
        step_of="الخطوة {n} من {total}", show="أرني", skip="تخطّي", close_guide="إغلاق الإرشاد", again="من جديد",
        steps=[("التقط لقطة", "انقر الزر الدائري عند الحافة، أو اضغط \u2066⌃⌥S\u2069."),
               ("اختر منطقة", "اسحب فوق جزء من صفحة الرحلات. و Return يلتقط الشاشة كلها."),
               ("صارت على الحبل", "انقر الصورة لتنسخها."),
               ("افتح الرسائل", "افتح الدردشة من Dock. هناك يُظهر Snapfly زر الإرسال."),
               ("أرسل بنقرة", "الزر فوق الدردشة يرسل كل ما على الحبل."),
               ("المؤقت والتسجيل", "في قائمة Snapfly في الأعلى تجد المؤقت وتسجيل الشاشة.")],
        done=("أحسنت", "هذا هو Snapfly ببساطة. نزّله لجهاز Mac الخاص بك."),
    ),

    start_h="ابدأ في أربع خطوات.",
    start_p="من التنزيل حتى أول لقطة على الحبل.",
    start=[
        ("نزّله", "نزّل Snapfly.zip واسحب Snapfly إلى «التطبيقات». موقّع ومُعتمَد من Apple."),
        ("افتحه", "يعيش Snapfly في شريط القوائم. في المرة الأولى اختر «تشغيل»، فتُعلَّق لقطاتك على الحبل."),
        ("اسمح له", "يطلب macOS مرة واحدة السماح بتسجيل الشاشة وبتسهيلات الاستخدام. وتعرض الإعدادات › الأذونات كليهما."),
        ("أول لقطة", "اضغط \u2066⌃⌥S\u2069 واسحب فوق أي شيء. نقرة واحدة تنسخها، وطائرتها الورقية ترسلها إلى الدردشة."),
    ],

    say_h="قل ما تريد إخفاءه.",
    say_p="اضغط مطوّلًا على لقطة، واختر «إخفاء جزء…»، ثم قلها بكلماتك، مثل «كل شيء ما عدا المبلغ والتاريخ». يفهم Apple Intelligence الجملة، على جهازك. أو اسحب مربعًا فوق ما تريد إخفاءه.",
    say_try="جرّبه: انقر مثالًا، أو اكتب ما تريد.",
    say_file="لقطة شاشة 2026-10-23 في 9.41.12 ص",
    say_label="نافذة «إخفاء جزء» وفيها تحويل بنكي",
    say_hand="اسحب فوق أي شيء لإخفائه. انقر على مربع لإظهار ما تحته من جديد.",
    rcpt=dict(title="تم التحويل", date="23 أكتوبر 2026 · 09:41", amount="1.250,00 €",
              from_l="من", to_l="إلى", ref_l="البيان", addr_l="العنوان", email_l="البريد", phone_l="الهاتف",
              from_name="لينا هوفمان", from_iban="DE89 3704 0044 0532 0130 00",
              to_name="يوناس فيبر", to_iban="DE02 1203 0000 0000 2020 51",
              ref="إيجار نوفمبر", addr="شارع ليندن 12، 10969 برلين",
              email="lena.hoffmann@example.com", phone="+49 30 1234 5678"),

    styles_h="ثماني طرق للتعليق.",
    styles_p="اختر ما تُعلَّق عليه لقطاتك. وكل شيء آخر يعمل بالطريقة نفسها.",
    styles={
        "Clothesline": "صور مائلة تتأرجح على المشابك.",
        "Glass shelf": "صور منتصبة على رف من Liquid Glass، مثل Dock.",
        "Island": "سوداء، تتدلّى من أعلى الشاشة كأن النوتش اتّسعت.",
        "Card stack": "كومة عند حافة الشاشة تنفرد حين تقترب منها، وفوقها العدد.",
        "Wire": "مستقيمة على سلك مشدود، ثابتة على مشابكها.",
        "Floating": "وحدها في صف، بلا شيء خلفها.",
        "Filmstrip": "لقطات على شريط داكن، بثقوب على حافتيه.",
        "Fan": "في قوس ينزل من الوسط، مثل ورق اللعب في اليد.",
    },

    design_h="لا شيء يغادر جهازك.",
    design_points=["بلا حساب.", "بلا إعلانات.", "بلا تحليلات."],
    design_p="قراءة النص والتغطية والترجمة والوصف، كلها تحدث على جهاز Mac الخاص بك، بأدوات Apple نفسها. لا يُرفع شيء إلا إذا طلبت ذلك: «نسخ الرابط» يرسل تلك الصورة وحدها، و«المزامنة» مع جهاز iPhone ترسل نسخًا مغطّاة عبر iCloud الخاص بك.",
    design_link="اقرأ سياسة الخصوصية",

    close_h="علّق أول لقطة شاشة لك.",
    close_note="مجاني · macOS 14 أو أحدث · Apple silicon و Intel · 13 لغة · موقّع ومُعتمَد من Apple",

    footer_made=f"من صنع {MAKER}.",
    footer_based="مبني على Tendedero من Alejandro Buján، بترخيص MIT.",
    footer_tm="Mac و macOS علامتان تجاريتان لشركة Apple Inc.",
    footer_source="الشيفرة المصدرية",
    footer_contact="تواصل معنا",

    updated_label="آخر تحديث",
    updated="28 نوفمبر 2026",
    legal_updated="28 نوفمبر 2026",

    privacy_title="سياسة الخصوصية",
    privacy_short_h="باختصار",
    privacy_short="لا يجمع Snapfly أي بيانات شخصية. يعمل بالكامل على جهاز Mac الخاص بك، ولا يسأل من تلقاء نفسه إلا ساعةً ذرية عن الوقت، من أجل ختم الوقت، وإن شغّلت إثبات الوقت، يطلب ختم وقت موقَّعًا على بصمة التسجيل، لا على التسجيل نفسه. وإن أعددت المساعد الذكي بمفتاحك الخاص، فلا تذهب لقطة مغطّاة إلى Claude أو ChatGPT إلا حين تريد. ومع «نسخ الرابط» يبقى ملف مغطّى خلف رابط سبعة أيام، ثم يُحذف. وإن شغّلت «المزامنة»، تذهب نسخ مغطّاة إلى جهاز iPhone عبر iCloud الخاص بك. وهذا الموقع لا يستخدم ملفات تعريف الارتباط (الكوكيز) ولا أدوات تحليل.",
    privacy=[
        ("المسؤول",
         f"""<p>يطوّر Snapfly <bdi>{MAKER}</bdi>. لأي سؤال عن الخصوصية، راسلنا على <a href="mailto:{EMAIL}"><bdi>{EMAIL}</bdi></a>.</p>"""),
        ("تطبيق Snapfly",
         """<ul>
<li><strong>لا تُجمع أي بيانات.</strong> لا حساب في Snapfly، ولا تحليلات، ولا إعلانات، ولا تتبّع. لا يرسل التطبيق لقطاتك ولا نصوصها ولا أي شيء عنك إلينا أو إلى أي أحد.</li>
<li><strong>لا يخرج شيء من جهازك من تلقاء نفسه.</strong> قراءة النص في اللقطة، وتغطية المعلومات الخاصة، والبحث، والترجمة، والوصف، كلها تعمل على جهازك بأدوات Apple.</li>
<li><strong>ختم الوقت.</strong> ما دام «اختم التاريخ والوقت» مفعّلًا، يسأل Snapfly الساعة الذرية لمعهد PTB الألماني للقياس (<bdi>ptbtime1.ptb.de</bdi>) عن الوقت الدقيق لكل لقطة جديدة، بالطريقة التي تضبط بها الساعات نفسها (NTP). لا يخرج إلا هذا السؤال، بلا أي بيانات عنك أو عن لقطاتك. وحين يكون الختم وإثبات الوقت مطفأين ولا يكون المساعد الذكي مُعدًّا، لا يتصل التطبيق بالإنترنت أبدًا، إلا حين تختار «البحث عن تحديثات…»: عندها ينزّل أحدث إصدار من GitHub ولا يرسل شيئًا عنك.</li>
<li><strong>إثبات الوقت.</strong> ما دام «إثبات وقت التسجيل» مفعّلًا، وحين تختار «حفظ إثبات الوقت…» لتسجيل أو للقطة، يرسل Snapfly بصمة الملف (<bdi>SHA-256</bdi>) مع رقم عشوائي إلى جهة ختم الوقت لدى <bdi>Sectigo (Europe) SL</bdi> (<bdi>timestamp.sectigo.com</bdi>)، أو، إن لم تُجب، إلى جهة Sectigo العامة أو إلى <bdi>Free TSA</bdi> (<bdi>freetsa.org</bdi>)، ويتلقّى ختم وقت موقَّعًا. البصمة رمز قصير يُحسب من الملف، ولا يمكن إعادة بناء الملف منها، ويبقى الملف نفسه واسمه وكل ما يخصّك على جهاز الـMac.</li>
<li><strong>المساعد الذكي، فقط إن أعددته.</strong> في الإعدادات › المساعد الذكي يمكنك أن تعطي Snapfly مفتاح API الخاص بك لـ Claude (من Anthropic) أو ChatGPT (من OpenAI). ويبقى المفتاح في سلسلة مفاتيح جهاز Mac. وحين تحفظه، أو تفتح ذلك القسم، أو تختار «تحقّق مجددًا»، يسأل Snapfly بالمفتاح Anthropic أو OpenAI عن قائمة النماذج التي يحق له استخدامها، ليتأكد أنه يعمل؛ ولا يذهب معه شيء آخر. ولا يرسل Snapfly لقطة إلا حين تختار لها «اكتب ردًا» أو «اشرح» أو «تفاصيل الطلب»: عندها يرسل تلك اللقطة، ومعلوماتها الخاصة مغطّاة كما لدردشة ذكاء اصطناعي، وما تكتبه معها، من جهاز Mac مباشرة إلى Anthropic أو OpenAI. وإن شغّلت «اكتشف المزيد مع Claude» (أو ChatGPT) في الخصوصية، تذهب كلمات كل لقطة إلى هناك أيضًا، لتُغطّى المعلومات الخاصة التي فاتت التغطية؛ وهذا الخيار مطفأ حتى تشغّله. وعلى جهاز iPhone تُعدّه من المزيد › المساعد الذكي؛ ويبقى المفتاح في سلسلة مفاتيح الـ iPhone، ولا تذهب النسخة المحمية من الصورة، لا الأصل أبدًا، وأسئلتك عنها مباشرة إلى Anthropic أو OpenAI إلا حين تلمس «اشرح» في «حماية الصورة». وإن شغّلت هناك «اكتشف المزيد مع Claude» (أو ChatGPT)، تذهب أيضًا كلمات كل لقطة شاشة وكل صورة تحميها، ولا تذهب أبدًا كلمات الصفحات الممسوحة ولا مشاريع PDF: فهذه تُغطّى على الـ iPhone وحده. ويطلب Snapfly من OpenAI في كل طلب ألّا يُحفظ لاسترجاعه لاحقًا. وما يفعله المزوّد بها تحكمه سياسة الخصوصية لديه وحسابك عنده، الذي يُحتسب عليه كل طلب. ولا يصلنا شيء من ذلك.</li>
<li><strong>معلوماتك أنت، فقط إن أضفتها.</strong> في «إخفاء دائمًا» على جهاز Mac وعلى جهاز iPhone يمكنك أن تضيف اسمك وعنوانك وبطاقاتك وحساباتك البنكية، ليغطّيها Snapfly، حتى حين تُكتب بطرق أخرى. وتبقى في سلسلة مفاتيح الـ Mac أو الـ iPhone الذي تضيفها عليه، هناك فقط، ولا تذهب أبدًا إلى iCloud؛ ولا تحويها النسخة الاحتياطية للـ iPhone إلا مختومة لذلك الـ iPhone نفسه، فلا يستطيع جهاز آخر فتحها. ولا تعرض الإعدادات رقم البطاقة أو الحساب إلا بأرقامه الأربعة الأخيرة. ولا تُرسَل أبدًا ولا تُسجَّل أبدًا، وقبل أن تذهب كلمات لقطة إلى المساعد الذكي، حين يكون «اكتشف المزيد مع Claude» (أو ChatGPT) مفعّلًا، تُغطّى فيها كل معلوماتك، وكذلك ما تغطّيه قواعدك الخاصة.</li>
<li><strong>الروابط، فقط حين تختار «نسخ الرابط».</strong> عندها يرفع Snapfly تلك الصورة وحدها، كما تغادر الحبل ومعلوماتها الخاصة مغطّاة، أو ذلك التسجيل أو ملف PDF، إلى خدمة روابط Snapfly على Cloudflare (Cloudflare R2، في حساب المطوّر)، وينسخ الرابط. ويستطيع كل من لديه الرابط أن يرى الملف سبعة أيام؛ ثم يُحذف نهائيًا، أو قبل ذلك بـ «حذف الرابط». وحين يعرض تطبيق دردشة الرابط بصورة صغيرة، فإنه يجلب تلك الصورة بنفسه وقد يحتفظ بنسخة خاصة به، كما يحتفظ بما يُرسَل فيه؛ ولا يستطيع Snapfly حذفها. ولا يُحفظ معه اسم ولا حساب ولا عنوان؛ ولا ترى الخدمة عنوان IP الخاص بك إلا لصدّ عمليات الرفع الكثيرة دفعة واحدة، ولا تحفظه، وتحسب كم يرفع الجميع معًا في اليوم، لتبقى ضمن حدّ معيّن. وتبقى الروابط التي أنشأتها على جهاز Mac، ومعها المفتاح الذي يحذفها.</li>
<li><strong>المزامنة مع جهاز iPhone، فقط إن شغّلتها.</strong> إن شغّلت المزامنة على جهاز Mac من الإعدادات › المزامنة، وعلى جهاز iPhone من المزيد › Mac و iCloud، يُبقي Snapfly الجهازين متزامنين عبر iCloud الخاص بك، في قاعدة البيانات الخاصة بحسابك في Apple، التي لا تقرؤها إلا أجهزتك المسجَّلة فيه. والذي يذهب هو النسخة التي تغادر الحبل ومعلوماتها الخاصة مغطّاة، ومعاينة صغيرة منها، ومعلومات عنها: اسمها، ووقت التقاطها، وأنواع المعلومات المغطّاة، لا الكلمات المغطّاة أبدًا. ولا تذهب الأصول إلا إن اخترت «الأصول أيضًا»، ولا يذهب منها إلا ما التُقط بعد ذلك. ومحتوى كل سجل مشفّر بمفاتيح iCloud الخاصة بك؛ وتشفّر Apple الصور في iCloud، تشفيرًا تامًّا بين الطرفين فقط إن كنت قد شغّلت «حماية البيانات المتقدمة» لـ iCloud. ولا يذهب شيء من ذلك إلينا ولا يمرّ عبر خادم لـ Snapfly. وإن أطفأتها، لا يذهب شيء بعد ذلك؛ ويبقى ما في iCloud حتى تزيل بيانات Snapfly من إعدادات iCloud.</li>
<li><strong>الربط برمز، لحساب Apple آخر.</strong> حين يُدخل جهاز iPhone مسجَّل بحساب Apple آخر الرمز الذي يعرضه جهاز Mac في الإعدادات › المزامنة › «عرض الرمز…» (رمز جديد كل 30 ثانية)، وتوافق على جهاز Mac، يشارك جهاز Mac لقطاته المتزامنة عبر iCloud مع ذلك الحساب وحده. عندها يرى الـ iPhone ما يزامنه جهاز Mac، وما يرسله يُعلَّق على حبلك. وللربط تبقى ملاحظات قصيرة مختومة بالرمز في قاعدة بيانات iCloud العامة الخاصة بـ Snapfly نحو دقيقة: أسماء الجهازين ومعرّف iCloud لا يدلّ على أحد. و«افصل…» على جهاز Mac يُخرج الحساب من المشاركة من جديد.</li>
<li><strong>ملفاتك.</strong> يقرأ Snapfly لقطات الشاشة في المجلدات التي تسمح له بمراقبتها، وفي نسخة Mac App Store مجلد Snapfly داخل «الصور»، والصور وملفات PDF التي تعطيه إياها بنفسك. ولا ينسخ لقطة أو يرسلها أو ينقلها أو يحذفها إلا حين تطلب ذلك، أو، إن أبقيت هذا الإعداد مفعّلًا، بعد أن ترسلها إلى دردشة. والصورة أو ملف PDF الذي تعطيه إياه يبقى في مكانه دون تغيير، وما يخرج من الحبل نسخة منه: صورة بلا مكان التقاطها ولا بيانات الكاميرا، وملف PDF أُعيد رسمه صفحةً صفحة مع تغطية البيانات التي اخترتها. و«تغطية الملفات» تفعل الشيء نفسه مع ملفات كثيرة دفعة واحدة، وتحفظ كل نسخة في مجلد جديد تختاره؛ وتُقرأ الملفات على جهازك، إلا إذا كان «اكتشف المزيد مع Claude» أو ChatGPT مفعّلًا في الخصوصية: عندها تذهب كلمات كل ملف إلى هناك.</li>
<li><strong>الصور المنسوخة.</strong> إن فعّلت «تعليق الصور المنسوخة»، ينظر Snapfly إلى الصور التي تنسخها ليعلّقها على الحبل. ويترك كل ما نُسخ مع نص أو ملف، وكل ما يعلّمه مدير كلمات المرور بأنه خاص.</li>
<li><strong>إذن تسهيلات الاستخدام</strong> يسمح لزر الإرسال بلصق اللقطة في التطبيق الذي تستخدمه، بالضغط على ⌘V هناك. وأثناء التقاط لقطة، يستخدمه التحديد الذكي ليسأل التطبيق الذي تحت المؤشر أين توجد فيه صورة أو زر، ليرسم حوله إطارًا: الموضع فقط، ولا يغادر شيء منه جهازك. وأثناء تصوير صفحة كاملة، يستخدمه Snapfly ليمرّر الصفحة وليسأل التطبيق أين توجد بعض الأشياء فيها، فيعرف كم تحرّكت الصفحة مع كل تمرير: الموضع فقط، ولا يغادر شيء منه جهازك. وأثناء تسجيل دليل، يستخدمه Snapfly ليسأل التطبيق الذي تنقر فيه عمّا نُقر هناك. وحين يكون ختم الوقت مفعّلًا، يسأل به Firefox وبعض المتصفحات الأخرى التي لا يمكن سؤالها بطريقة غيرها عن عنوان الصفحة الظاهرة في اللقطة. ولا يستخدمه Snapfly لأي شيء آخر. ويمكنك إيقافه في أي وقت من إعدادات النظام › الخصوصية والأمن › تسهيلات الاستخدام.</li>
<li><strong>إذن تسجيل الشاشة</strong> يسمح لـ Snapfly بالتقاط اللقطات والتسجيلات التي تطلبها، بـ <bdi dir="ltr">⌃⌥S</bdi> أو زر التصوير أو «تسجيل الشاشة» أو «تسجيل دليل». لا يلتقط شيئًا إلا حين تطلب، وما يلتقطه يبقى على جهازك.</li>
<li><strong>الأدلة.</strong> أثناء تسجيلك دليلًا، يلتقط Snapfly لقطة شاشة عند كل نقرة، ويسأل التطبيق الذي نقرت فيه، عبر تسهيلات الاستخدام، عمّا نُقر هناك: نوعه واسمه، لا ما تكتبه أبدًا. ولا يسجّل Snapfly ما تكتبه. ويبقى الدليل ولقطاته على جهازك، في مجلد Snapfly الخاص، آخر 20 دليلًا، حتى تحذفها. وما ترسله أو تحفظه من دليل تكون معلوماته الخاصة مغطّاة.</li>
<li><strong>مساحة العمل، فقط إن شغّلتها.</strong> في الإعدادات › مساحة العمل يمكنك أن تجعل Snapfly يحفظ اللقطات في مجلد على سطح المكتب، مع مجلد لكل نوع. ويبقى المجلد على جهازك وهو ملكك: لا يقرأ Snapfly ولا يكتب إلا في ذلك المجلد، وينقل اللقطات بين مجلداته حين تطلب، ولا ينقلها إلى سلة المهملات إلا حين تختار «نقل إلى سلة المهملات» أو «احذف…»، الذي يسألك أولًا. وإيقافها أو إزالة التطبيق لا يحذف شيئًا. وإن كان iCloud Drive يحفظ سطح المكتب، تنسخ Apple المجلد إلى iCloud، سواء كانت المعلومات الخاصة مغطّاة أم لا؛ وهذه خدمة Apple واختيارك أنت.</li>
<li><strong>الصوت في تسجيلات الشاشة، فقط إن اخترته.</strong> في الإعدادات › عام يمكنك أن تجعل التسجيلات تلتقط صوت جهاز Mac، أو الميكروفون، أو كليهما. ويسألك macOS قبل استخدام الميكروفون أول مرة. والصوت في التسجيل فقط، ويبقى مثله على جهازك، ولا يذهب إلى أي مكان.</li>
<li><strong>الترجمة النصية تُصنع على جهازك.</strong> عند اختيار «أنشئ ترجمة نصية» في الاستوديو يسمع التعرّف على الكلام في macOS صوت التسجيل على جهاز Mac وحده، لا على أي خادم، ويسألك macOS أولًا. وتبقى الترجمة النصية مع التسجيل على جهازك، ولا يُرسل شيء.</li>
<li><strong>المتصفحات.</strong> كي يظهر زر الإرسال على مواقع الدردشة وحدها، يسأل Snapfly المتصفح الذي أمامك عن عنوان الصفحة المفتوحة، بعد أن تسمح له. وحين يكون ختم الوقت مفعّلًا، يُظهر ختم اللقطة الجديدة أيضًا العنوان الكامل للصفحة التي كانت مفتوحة في المتصفح الظاهر في اللقطة، كما يحتاجه الدليل، دون اسم مستخدم أو كلمة مرور مكتوبة فيه؛ وأثناء تسجيل الشاشة والختم مفعّل، يسأل Snapfly المتصفح الظاهر في التسجيل (وهو المتصفح الذي أمامك حين تُسجَّل الشاشة كلها) عن صفحته نحو مرة كل ثانية، ويحفظ الصفحات مع التسجيل على جهازك، ويرسمها في الفيديو. قد يكون في العنوان بحث أو عنوان بريد إلكتروني أو رابط لتسجيل الدخول؛ ويذهب الختم مع كل نسخة تغادر الحبل، ومعه العنوان. ولا يرسل Snapfly العناوين إلى أي مكان، ولا يقرأ من المتصفح شيئًا آخر.</li>
<li>تعرض الإعدادات › الأذونات كل إذن منها، وهل هو مسموح، وكيف تغيّره.</li>
<li><strong>ما يُقرأ يبقى في الذاكرة قليلًا فقط.</strong> كي لا تُقرأ اللقطة من جديد بعد تغيير أحد الإعدادات، يحتفظ Snapfly بالنص المقروء من آخر الصور في الذاكرة، لا على القرص أبدًا؛ وينساه تطبيق الـ iPhone حالما ينتقل إلى الخلفية، إلا إذا شغّلت «معالجة أسرع للصور» (أدناه). ولا يتذكّر تطبيق الـ iPhone اللقطات التي حميتها مؤخرًا إلا بمعرّفها في تطبيق الصور. ومدة كل خطوة من خطوات التغطية تُكتب في سجل الجهاز رقمًا فقط، لا كلمة مقروءة أبدًا.</li>
<li><strong>المسح الضوئي وصور المستندات على جهاز iPhone.</strong> الصفحة الممسوحة أو صورة الصفحة تُعدَّل استقامتها وتُفتَّح وتُفحص على الـ iPhone، وتبقى في الذاكرة فقط حتى تحفظها أو تشاركها. والصورة التي تختارها بـ «احمِ صورة» لا يُنظر إليها إلا على الـ iPhone، لتمييز مستند مصوَّر من لقطة شاشة، ولا تُنظَّف إلا حين تلمس «تنظيف». واسم الصفحات الممسوحة يقترحه Apple Intelligence على الـ iPhone، من الكلمات خارج التغطيات فقط؛ ولا يغادر شيء منه الـ iPhone. ونص الصفحات الممسوحة (بصيغة «نص» في «الحفظ والمشاركة»، وفي «عرض النص») يُقرأ على الـ iPhone من الصفحات المغطّاة، فلا يكون فيه شيء مغطّى: لا في العرض، ولا في البحث، ولا في الترجمة، ولا في القراءة بصوت عالٍ. وتستخدم «قراءة بصوت عالٍ» صوت الـ iPhone نفسه؛ و«ترجمة» تسلّم النص إلى ترجمة النظام، ولا يرسل Snapfly شيئًا بنفسه. وتصحيحاتك للنص تبقى في الذاكرة ما دام المسح مفتوحًا؛ ولا يُنشأ ملف TXT أو CSV إلا حين تشاركه. وحين تلمس دردشة ذكاء اصطناعي مثل Claude أو ChatGPT، تحصل على النسخة المغطّاة، لا الأصل أبدًا، ومعها سؤال إن أردت؛ وليس لدى Snapfly مفتاح لها ولا يرسل شيئًا بنفسه: فالمحادثة تجريها أنت في تطبيقك.</li>
<li><strong>مشاريع PDF تبقى محمية على جهاز iPhone.</strong> يحتفظ مشروع PDF بنسخ من الملفات التي تضيفها، وبترتيب صفحاته، في مساحة التخزين الخاصة بـ Snapfly على الـ iPhone: مع الحماية الكاملة للملفات، فلا يمكن قراءتها ما دام الـ iPhone مقفلًا، ولا تدخل في النسخ الاحتياطية، ولا تُزامَن أبدًا. والملفات نفسها لا تتغيّر أبدًا. وكلمة سر ملف PDF تُطلب في كل مرة يُفتح فيها، ولا تُحفظ أبدًا. وإن حذفت مشروعًا، ذهبت نسخه. ومع التغطية، تكون كل صفحة في ملف PDF المحفوظ صورةً، ومعلوماتها الخاصة مغطّاة، ونصها مقروء من الصفحة المغطّاة. وما تغطّيه بيدك على صفحة يبقى مع المشروع، موضعه فقط، لا كلمة أبدًا، ويكون مغطّى في كل نسخة منه.</li>
<li><strong>معالجة أسرع للصور على جهاز iPhone، فقط إن شغّلتها.</strong> هي مطفأة حتى تشغّلها في الإعدادات، بعد صفحة تشرح ما تفعله؛ وسماحك لـ Snapfly برؤية صورك ليس موافقة عليها. عندها يقرأ الـ iPhone صورك من آخر 60 يومًا مسبقًا: لقطات الشاشة فقط، أو كل الصور التي سمحت بها، أو الصور التي تختارها فقط. والكلمات المقروءة، ومواضعها، وأنواع المعلومات التي فيها، تبقى على الـ iPhone وحده، في مجلد Snapfly الخاص، مقفلة ما دام الـ iPhone مقفلًا، ولا تدخل في النسخ الاحتياطية. ولا يُرسَل شيء منها إلى أي مكان، والصور الموجودة في iCloud فقط لا تُنزَّل لذلك. و«إيقاف مؤقت» يوقفها، و«حذف الفهرس المحلي» يحذف كل ما جُهّز، وإطفاؤها يحذفه أيضًا.</li>
<li><strong>إعداداتك</strong>، مثل شكل الحبل وما يُغطّى، تُحفظ على جهازك فقط.</li>
</ul>"""),
        ("خدمات Apple",
         """<p>تستخدم «ترجمة النص» ترجمة Apple على جهازك، وقد ينزّل macOS ملفات لغة من Apple لذلك. ويستخدم «وصف ذكي»، و«إخفاء جزء» حين تقول بجملة ما تريد إخفاءه، Apple Intelligence على جهازك. وحين تحصل على Snapfly من Mac App Store أو TestFlight، تتولّى Apple ذلك وفق سياسة الخصوصية الخاصة بها. وإن وافقت على مشاركة التحليلات مع مطوّري التطبيقات، فقد تعطينا Apple تقارير أعطال وإحصاءات استخدام مجهولة الهوية، نستخدمها فقط لإصلاح المشكلات. انظر <a href="https://www.apple.com/legal/privacy/">سياسة خصوصية Apple</a>.</p>"""),
        ("Snapfly Pro",
         """<p>يُشترى Snapfly Pro، الاشتراك الاختياري، داخل التطبيق عبر App Store من Apple. وتتولّى Apple الدفع وحسابك في Apple وفق سياسة الخصوصية الخاصة بها. ولا يصلنا من Apple اسم ولا عنوان بريد إلكتروني ولا بيانات دفع، بل تقارير المبيعات والاشتراكات وحدها، وهي تعرض أرقامًا مثل عدد المشتريات حسب البلد والمنتج، لا هوية من اشترى. ولكي تعرف نسخة Snapfly من App Store هل Pro مفتوح، تسأل App Store على جهازك هل هناك اشتراك فعّال، وقد يتحقّق App Store من ذلك لدى Apple. ولا تحتفظ إلا بالجواب، على الجهاز، ولا ترسل إلينا شيئًا من ذلك.</p>"""),
        ("هذا الموقع",
         """<p>هذا الموقع مستضاف على GitHub Pages، وهي خدمة من شركة GitHub, Inc. في الولايات المتحدة. حين تزوره، تتلقّى خوادم GitHub بيانات تقنية مثل عنوان IP ونوع المتصفح، وتسجّلها GitHub لحماية الخدمة. ولا نستطيع الوصول إلى هذه السجلات. والأساس القانوني هو مصلحتنا المشروعة في تقديم هذا الموقع بأمان (المادة 6(1)(f) من اللائحة العامة لحماية البيانات GDPR). انظر <a href="https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement">بيان خصوصية GitHub</a>.</p>
<p>لا يستخدم الموقع ملفات تعريف الارتباط، ولا يحمّل شيئًا من خدمات أخرى، ولا يستخدم أدوات تحليل. وإن اخترت لغة، يتذكّرها متصفحك في تخزينه المحلي، ولا يغادر ذلك جهازك أبدًا.</p>"""),
        ("البريد الإلكتروني",
         """<p>إن راسلتنا، نستخدم بريدك ورسالتك فقط للرد عليك، ونحذفهما حين لا تعود هناك حاجة إليهما (المادة 6(1)(b) و(f) من GDPR).</p>"""),
        ("الأطفال",
         """<p>لا يجمع Snapfly بيانات من أي أحد، ومن ذلك الأطفال.</p>"""),
        ("حقوقك",
         """<p>بموجب GDPR لك الحق في الاطلاع على بياناتك وتصحيحها وحذفها، وفي تقييد معالجتها أو الاعتراض عليها، وفي نقلها. ويحق لك أيضًا تقديم شكوى إلى سلطة رقابية لحماية البيانات. وبما أن Snapfly لا يحتفظ بأي بيانات عنك، فنادرًا ما ينطبق ذلك، لكن يمكنك مراسلتنا في أي وقت.</p>"""),
        ("التغييرات",
         """<p>إن تغيّرت هذه السياسة، نحدّث هذه الصفحة والتاريخ في أعلاها.</p>"""),
    ],

    terms_title="شروط الاستخدام",
    terms_short="Snapfly مجاني. أما Snapfly Pro فاشتراك اختياري تبيعه Apple عبر App Store. وتغطية المعلومات الخاصة لا تكون جزءًا من Pro أبدًا.",
    terms=[
        ("1. النطاق والمزوّد",
         f"""<p>تسري هذه الشروط على تطبيقَي Snapfly لجهاز Mac وجهاز iPhone، وعلى اشتراك Snapfly Pro. ويقدّم التطبيقين <bdi>{MAKER}</bdi> («نحن»). ويمكنك مراسلتنا على <a href="mailto:{EMAIL}"><bdi>{EMAIL}</bdi></a>.</p>"""),
        ("2. Snapfly مجاني",
         """<p>Snapfly مجاني ويعمل دون حساب. وتحصل عليه من هذا الموقع أو من App Store.</p>"""),
        ("3. Snapfly Pro",
         f"""<p>Snapfly Pro اشتراك اختياري يتجدّد تلقائيًا، شهريًا أو سنويًا. وتشترك فيه داخل التطبيق عبر App Store. والبائع للعملاء في الاتحاد الأوروبي هو <bdi>Apple Distribution International Ltd.</bdi> («Apple»)، ويخضع الشراء <a href="{APPLE_TERMS_EU}">لشروط وأحكام خدمات الوسائط من Apple</a> في نسختها الخاصة ببلدك.</p>
<p>يعرض لك التطبيق السعر والمدة قبل أن تشترك، ثم تعرضهما نافذة الشراء من Apple مرة أخرى. ويُبرَم العقد مع Apple حين تؤكّد الشراء في تلك النافذة. وتتولّى Apple الفوترة وتحصيل المبلغ. واشتراك واحد يفتح Pro في Snapfly من App Store على جهاز Mac وعلى جهاز iPhone، حين يكون كلاهما مسجَّل الدخول بحساب Apple نفسه.</p>
<p>حتى يبدأ Pro، كل المزايا مجانية. وإن استخدمت Snapfly على جهاز Mac أو iPhone قبل أن يبدأ Pro، تبقى كل مزاياه متاحة على ذلك الجهاز بعدها، حتى دون Pro. وتغطية المعلومات الخاصة لا تكون جزءًا من Pro أبدًا.</p>"""),
        ("4. التجديد والإلغاء",
         f"""<p>يتجدّد الاشتراك تلقائيًا للمدة نفسها وبالسعر المعروض، ما لم تُلغِه قبل نهاية المدة الحالية بـ 24\u00a0ساعة على الأقل. وإن عرض التطبيق فترة تجربة مجانية، فإنها تتحوّل بالطريقة نفسها إلى اشتراك مدفوع، ما لم تُلغِ قبل نهايتها بـ 24\u00a0ساعة على الأقل. ويمكنك الإلغاء في أي وقت من حساب Apple، في <a href="{APPLE_SUBSCRIPTIONS}">الاشتراكات</a>. وعندها ينتهي الاشتراك بانتهاء المدة التي دفعت ثمنها.</p>
<p>وإن ارتفع السعر، تُعلمك Apple بالبريد الإلكتروني قبل 30\u00a0يومًا على الأقل. وإن لم توافق، يمكنك الإلغاء دون أي تكلفة قبل أن يسري السعر الجديد. وحيث تلزم موافقتك، تطلبها Apple منك؛ ودونها ينتهي الاشتراك قبل أن يسري السعر الجديد.</p>"""),
        ("5. الانسحاب",
         """<p>بصفتك مستهلكًا، يمكنك الانسحاب من شراء Snapfly Pro خلال 14\u00a0يومًا. وتجد طريقة ذلك، عبر الإنترنت أيضًا، ومتى ينتهي هذا الحق مبكرًا، في صفحة <a href="withdrawal.html">حق الانسحاب من العقد</a>.</p>"""),
        ("6. الترخيص",
         f"""<p>يُرخَّص لك Snapfly من App Store بموجب <a href="{APPLE_EULA}">اتفاقية ترخيص المستخدم النهائي للتطبيقات المرخّصة</a> من Apple (<bdi>Standard EULA</bdi>)، مع هذه الشروط. والشيفرة المصدرية لـ Snapfly منشورة على <a href="{REPO}">GitHub</a>، وترخيصها في ملف <bdi>LICENSE</bdi> هناك.</p>"""),
        ("7. ما يمكننا أن نعد به",
         """<p>نصنع Snapfly بعناية، لكننا لا نستطيع أن نعد بأنه خالٍ من الأخطاء أو متاح دائمًا. ويتطوّر Snapfly باستمرار، لذا قد تتغيّر مزاياه. والمزايا التي يضيفها Pro مذكورة في التطبيق. ولا يمسّ ذلك حقوقك التي يكفلها القانون.</p>"""),
        ("8. المسؤولية",
         """<p>نتحمّل المسؤولية دون حدّ عن العمد والإهمال الجسيم، وعن الإضرار بالحياة أو الجسد أو الصحة، وبموجب قانون المسؤولية عن المنتجات الألماني، وحيث نكون قد قدّمنا ضمانًا.</p>
<p>وعن الإهمال البسيط لا نتحمّل المسؤولية إلا إذا أخللنا بالتزام جوهري، أي التزام لا يقوم العقد إلا به ويحق لك أن تعتمد عليه عادةً. وعندها تقتصر مسؤوليتنا على الضرر المعتاد والمتوقَّع في عقد كهذا.</p>
<p>وفيما عدا ذلك لا نتحمّل أي مسؤولية.</p>"""),
        ("9. الخصوصية",
         """<p>طريقة تعامل Snapfly مع البيانات مذكورة في <a href="privacy.html">سياسة الخصوصية</a>.</p>"""),
        ("10. القانون الواجب التطبيق وتسوية النزاعات",
         """<p>يسري القانون الألماني. وبصفتك مستهلكًا، تحتفظ بالحماية التي تمنحك إياها الأحكام الإلزامية في البلد الذي تقيم فيه عادةً.</p>
<p>ولسنا ملزمين ولا مستعدين للمشاركة في إجراءات أمام جهة لتسوية نزاعات المستهلكين.</p>"""),
        ("11. التغييرات",
         """<p>تسري النسخة المعروضة في هذه الصفحة اعتبارًا من التاريخ المذكور في أعلاها. وإن تغيّرت هذه الشروط في غير صالحك، فلا يسري التغيير على اشتراك قائم إلا بعد موافقتك.</p>"""),
    ],

    withdrawal_title="حق الانسحاب من العقد",
    withdrawal_short="تبيع Apple اشتراك Snapfly Pro. ويمكنك الانسحاب من الشراء خلال 14\u00a0يومًا، عبر الإنترنت لدى Apple، دون ذكر أي سبب. ويمكنك إلغاء الاشتراك في أي وقت.",
    withdrawal_button="الانسحاب من العقد",
    withdrawal_cancel="إلغاء الاشتراك من هنا",
    withdrawal=[
        ("1. من يبيع Snapfly Pro",
         f"""<p>للعملاء في الاتحاد الأوروبي، تبيع <bdi>Apple Distribution International Ltd.</bdi> («Apple») اشتراك Snapfly Pro بصفتها التاجر المسجَّل. ويقدّم <bdi>{MAKER}</bdi> التطبيق. ويخضع الشراء <a href="{APPLE_TERMS_EU}">لشروط وأحكام خدمات الوسائط من Apple</a> في نسختها الخاصة ببلدك. وتعرض هذه الصفحة ما تقوله تلك الشروط عن الانسحاب والإلغاء؛ وإن اختلفت الصفحة عنها، فالعبرة بشروط Apple.</p>"""),
        ("2. حقك في الانسحاب",
         """<p>يمكنك الانسحاب من الشراء خلال 14\u00a0يومًا من استلام إيصال Apple، دون ذكر أي سبب. وفي الاشتراك يسري هذا الحق على اشتراكك الأول، لا على تجديداته. ويكفي للالتزام بالمهلة أن ترسل انسحابك قبل انقضاء الأيام الأربعة عشر.</p>"""),
        ("3. الانسحاب عبر الإنترنت",
         """<p>تتيح Apple لذلك وظيفة انسحاب عبر الإنترنت:</p>
<ol>
<li>اختر «الانسحاب من العقد» في الأعلى، أو الزر نفسه في شاشة Snapfly Pro داخل التطبيق، وسجّل الدخول بحساب Apple.</li>
<li>في سجل المشتريات، اختر شراء Snapfly Pro، ثم <bdi lang="en">Withdraw Transaction</bdi> (سحب المعاملة).</li>
<li>اختر <bdi lang="en">Next</bdi> (التالي)، ثم <bdi lang="en">Confirm</bdi> (تأكيد).</li>
<li>ترسل لك Apple دون تأخير بالبريد الإلكتروني تأكيدًا باستلام انسحابك، يتضمّن مضمونه وتاريخ وصوله ووقته.</li>
</ol>"""),
        ("4. طرق أخرى للانسحاب",
         f"""<p>يمكنك أيضًا أن تنسحب بإرسال إعلان واضح بقرارك إلى Apple، برسالة ورقية أو بالبريد الإلكتروني، على العنوان:</p>
<p>{ADI_LINES_AR}</p>
<p>ويمكنك استخدام النموذج أدناه، لكنه ليس إلزاميًا.</p>
<blockquote>
<p><strong>نموذج الانسحاب من العقد</strong></p>
<p>(املأ هذا النموذج وأرسله فقط إن أردت الانسحاب من العقد.)</p>
<ul>
<li>إلى <bdi>{ADI_ONE_LINE}</bdi>:</li>
<li>أُعلمكم/نُعلمكم (*) بأنني/بأننا (*) أنسحب/ننسحب (*) من العقد الذي أبرمته/أبرمناه (*) لتقديم الخدمة التالية: Snapfly Pro، رقم الطلب [من إيصال Apple]</li>
<li>تاريخ الطلب (*)/تاريخ الاستلام (*)</li>
<li>اسم المستهلك (المستهلكين)</li>
<li>عنوان المستهلك (المستهلكين)</li>
<li>عنوان البريد الإلكتروني لحساب Apple</li>
<li>توقيع المستهلك (المستهلكين) (فقط إن أُرسل هذا النموذج على الورق)</li>
<li>التاريخ</li>
</ul>
<p>(*) احذف ما لا ينطبق.</p>
</blockquote>"""),
        ("5. آثار الانسحاب",
         """<p>تردّ لك Apple ما دفعته خلال 14\u00a0يومًا من استلام انسحابك، بوسيلة الدفع نفسها التي استخدمتها في الشراء، ودون أي رسوم عليك.</p>"""),
        ("6. متى ينتهي الحق مبكرًا",
         """<p>وفق شروط Apple، لا يمكنك الانسحاب بعد أن يبدأ التسليم بموافقتك الصريحة وإقرارك بأنك تفقد بذلك حقك في الانسحاب.</p>"""),
        ("7. إلغاء الاشتراك",
         f"""<p>يمكنك الإلغاء في أي وقت من حساب Apple، في <a href="{APPLE_SUBSCRIPTIONS}">الاشتراكات</a>. وعندها ينتهي الاشتراك بانتهاء المدة التي دفعت ثمنها. وإن كان بلدك الأساسي ألمانيا، تمنحك <a href="{APPLE_TERMS_DE}">شروط Apple الخاصة بألمانيا</a> أيضًا الحق في إلغاء الاشتراك في أي وقت بأثر فوري واسترداد ما يقابل المدة الباقية من المبلغ. ولفعل ذلك، تواصل مع دعم Apple أو اتصل بالرقم <bdi dir="ltr">0800\u00a06645\u00a0451</bdi>. وتشرح Apple طريقة الإلغاء في <a href="https://support.apple.com/ar-ae/118428">إلغاء اشتراك من Apple</a>.</p>"""),
        ("8. أسئلة",
         f"""<p>إن كانت لديك أسئلة عن Snapfly Pro، راسلنا على <a href="mailto:{EMAIL}"><bdi>{EMAIL}</bdi></a>. أما الانسحاب نفسه فترسله إلى Apple، كما هو موضّح أعلاه.</p>"""),
    ],

    support_title="الدعم",
    support_intro="أسئلة أو مشكلات أو أفكار؟ راسلنا بالعربية أو الألمانية أو الإنجليزية.",
    support_mail="راسلنا بالبريد",
    support_subject="Snapfly",
    faq_h="أسئلة وأجوبة",
    faq=[
        ("كيف أثبّت Snapfly؟",
         """<p>نزّل الملف Snapfly.zip وافتحه، ثم اسحب Snapfly إلى مجلد «التطبيقات». التطبيق موقّع ومُعتمَد من Apple، فيفتح مثل أي تطبيق آخر. يعيش Snapfly في شريط القوائم في الأعلى، وليس له أيقونة في Dock.</p>"""),
        ("كيف تصل لقطاتي إلى الحبل؟",
         """<p>عند فتح Snapfly أول مرة، يعرض أن يتولّى لقطات الشاشة. اختر «تشغيل»، فتُعلَّق كل لقطة تلتقطها على الحبل بدل أن تصل إلى سطح المكتب. ويمكنك تغيير ذلك متى شئت من «تولّي لقطات الشاشة» في قائمة Snapfly في شريط القوائم.</p>
<p>في نسخة Mac App Store، افتح تطبيق «لقطة الشاشة»، وانقر «خيارات»، واختر «موقع آخر»، ثم اختر مجلد Snapfly داخل «الصور».</p>"""),
        ("كيف أُنزل الحبل؟",
         """<p>أرِح المؤشر عند الحافة العليا للشاشة، في شريط القوائم، فينزل الحبل. أو اضغط <bdi class="chord" dir="ltr"><kbd>⌃</kbd><kbd>⌥</kbd><kbd>T</kbd></bdi>. وحين تبتعد يختفي من جديد.</p>"""),
        ("كيف ألتقط لقطة شاشة بـ Snapfly؟",
         """<p>اضغط <bdi class="chord" dir="ltr"><kbd>⌃</kbd><kbd>⌥</kbd><kbd>S</kbd></bdi>، أو انقر زر التصوير عند حافة الشاشة. ثم اسحب فوق منطقة، أو انقر نافذة، أو اضغط Return لالتقاط الشاشة كلها. تُعلَّق اللقطة على الحبل فورًا. وفي المرة الأولى يطلب منك macOS السماح لـ Snapfly بتسجيل الشاشة.</p>
<p>ولالتقاط قائمة تُغلق حين تنقر، اختر «التقاط صورة للشاشة بمؤقت» من قائمة Snapfly في شريط القوائم، واختر عدد الثواني، ثم افتح القائمة قبل أن ينتهي العد.</p>"""),
        ("كيف أسجّل الشاشة؟",
         """<p>اختر «تسجيل الشاشة» من قائمة Snapfly في شريط القوائم، أو اضغط <bdi class="chord" dir="ltr"><kbd>⌃</kbd><kbd>⌥</kbd><kbd>R</kbd></bdi>. اسحب فوق منطقة أو انقر نافذة. وللإيقاف انقر الزر الأحمر في أسفل الشاشة. يُعلَّق التسجيل على الحبل؛ اضغط عليه مطوّلًا واختر «إنشاء GIF» لتحوّله إلى صورة GIF.</p>"""),
        ("هل أستطيع إرسال رسالة مع الصور؟",
         """<p>اضغط مطوّلًا على زر الإرسال فوق الدردشة، أو انقره بالزر الأيمن واختر «إرسال مع رسالة…». اكتب رسالتك واضغط Return: تذهب الصور أولًا، ثم كلماتك.</p>"""),
        ("كيف أغيّر ترتيب الصور على الحبل؟",
         """<p>اسحب اللقطة يمينًا أو يسارًا على طول الحبل. و«إرسال الكل» و«نسخ الكل» يحافظان على هذا الترتيب. ومع VoiceOver استخدم «نقل إلى الأمام» و«نقل إلى الخلف».</p>"""),
        ("كيف أرسل لقطة إلى دردشة؟",
         """<p>انقر في خانة الكتابة في الدردشة، ثم انقر الطائرة الورقية على اللقطة. أو اضغط <bdi class="chord" dir="ltr"><kbd>⌃</kbd><kbd>⌥</kbd><kbd>V</kbd></bdi> لإرسال أحدث لقطة. ولإرسال عدة لقطات معًا، انقرها أولًا وأنت ضاغط على ⌘.</p>"""),
        ("زر الإرسال يقول «غير مسموح بعد».",
         """<p>عند الإرسال يضغط Snapfly ⌘V نيابة عنك، ولذلك يطلب macOS إذن تسهيلات الاستخدام. وفي Snapfly تعرض الإعدادات › الأذونات كل إذن يستخدمه، وهل هو مسموح، وزرًّا واحدًا للسماح به.</p>
<ol>
<li>افتح إعدادات النظام › الخصوصية والأمن › تسهيلات الاستخدام.</li>
<li>إن كان Snapfly في القائمة، فشغّله.</li>
<li>إن لم يكن، انقر +، واختر Snapfly من «التطبيقات»، وانقر «فتح»، ثم شغّله.</li>
<li>أغلق Snapfly وافتحه من جديد.</li>
</ol>"""),
        ("كيف أصنع ملف PDF؟",
         """<p>اضغط مطوّلًا على اللقطة، أو انقرها بالزر الأيمن، واختر «إنشاء PDF». ولوضع عدة لقطات في ملف واحد، انقرها أولًا وأنت ضاغط على ⌘، ثم انقر زر PDF على اللافتة في آخر الحبل. وصفحة الموقع كاملةً توضع على أوراق بمقاس A4 أو US Letter، واضحة ومقسومة بين سطرين: اختر «تصوير الصفحة كاملة كملف PDF» من شريط القوائم، فيُعلَّق ملف PDF جاهزًا للإرسال بعد تصوير الصفحة.</p>"""),
        ("كيف أغطّي المعلومات الخاصة؟",
         """<p>افتح الإعدادات › الخصوصية واختر ما يُغطّى. ولتغطية شيء فاتته التغطية، اضغط مطوّلًا على اللقطة واختر «إخفاء جزء…»، ثم اسحب فوقه أو قل ما تريد إخفاءه، مثل «كل شيء ما عدا المبلغ والتاريخ».</p>"""),
        ("على أي أجهزة Mac يعمل Snapfly؟",
         """<p>على macOS 14 Sonoma أو أحدث، بمعالجات Apple silicon و Intel. تحتاج «ترجمة النص» إلى macOS 15. ويكتب «وصف ذكي» بـ Apple Intelligence إن كانت في جهازك، وإلا فيستخدم عنوان اللقطة.</p>"""),
        ("كيف أحذف Snapfly؟",
         """<p>أغلقه من قائمته في شريط القوائم، ثم اسحب Snapfly من «التطبيقات» إلى سلة المهملات. واللقطات التي احتفظت بها تبقى حيث حفظتها.</p>"""),
        ("شيء آخر لا يعمل.",
         f"""<p>راسلنا على <a href="mailto:{EMAIL}"><bdi>{EMAIL}</bdi></a> واذكر إصدار macOS وما حدث. لقطة الشاشة تساعد. ويمكنك أيضًا <a href="{REPO}/issues">فتح بلاغ على GitHub</a>.</p>"""),
    ],

    notfound_title="الصفحة غير موجودة",
    notfound_p="هذه الصفحة ليست على الحبل.",
    notfound_link="إلى الصفحة الرئيسية",
)
