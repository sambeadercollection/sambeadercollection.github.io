HOW TO UPLOAD TO GITHUB (first time, and every time something changes)
 1. Unzip this file on your computer. Open github.com/sambeadercollection/sambeadercollection.github.io
 2. Click  Add file > Upload files.
 3. Drag in EVERYTHING that is inside the unzipped folder (all files, the "images" folder and the ".github" folder).
    - If you cannot see the ".github" folder: Windows > View > Show hidden items; Mac > press Command+Shift+Period.
    - If the ".github" folder will not upload, see the note at the end of this file.
 4. Click  Commit changes.  Wait 1-2 minutes, then open https://sambeadercollection.github.io
 5. Later, when only the website changes, upload just the new index.html. GitHub rebuilds the feeds by itself.

SAM BEADER COLLECTION - AUTOMATIC PRODUCT FEEDS

FILES
 products.csv         Meta feed (Facebook, Instagram, WhatsApp catalogue)
 tiktok-products.csv  TikTok catalogue feed
 feed.xml             RSS feed of new items for Mailchimp emails (feed-state.json remembers when each item was first added)
 images/              one photo per product (SB-001.jpg ...)
 generate_feed.py     rebuilds the three items above from index.html
 .github/workflows/update-feed.yml   runs generate_feed.py automatically on GitHub

ONE-TIME SETUP
 1. Put ALL of these files in the same GitHub repository as index.html (keep the .github folder).
 2. SITE_URL in generate_feed.py is already set to https://sambeadercollection.github.io (change it only if your address changes).
 3. Turn on GitHub Pages for the repository so the images and CSV files have public web addresses.
 4. Meta Commerce Manager: Catalog > Data sources > Data feed > Scheduled feed > paste  https://sambeadercollection.github.io/products.csv  (daily).
 5. TikTok Catalog Manager: add a data feed from URL  https://sambeadercollection.github.io/tiktok-products.csv  (daily).
    Check TikTok's own template for the columns and currency it accepts for your country.

AFTER THAT
 Whenever index.html changes on GitHub (a new product added), GitHub rebuilds the feeds by itself.
 Meta and TikTok then pick up the new product on their next scheduled refresh.

MAILCHIMP - AUTOMATIC "NEW ITEM" EMAILS TO SUBSCRIBERS
 1. Create a free Mailchimp account and an Audience. Audience > Signup forms > Embedded forms: copy the form "action" address
    (it looks like https://xxxx.us21.list-manage.com/subscribe/post?u=...&id=...).
 2. Open index.html, find  const MC='';  and paste that address between the quotes. Upload index.html to GitHub.
 3. Mailchimp > Create > Email > Automated > "Share blog updates" (RSS) and use  https://sambeadercollection.github.io/feed.xml
    Mailchimp then emails your subscribers whenever a new item appears in the feed.
 REVIEWS AND SUBSCRIPTIONS ALSO EMAIL sambeadercollection@gmail.com (through FormSubmit; the first message asks you to confirm once).

IF THE .github FOLDER WILL NOT UPLOAD
 In your repository click Add file > Create new file. In the name box type:  .github/workflows/update-feed.yml
 Open the file update-feed.yml from this zip in Notepad, copy everything, paste it in, then click Commit changes.

