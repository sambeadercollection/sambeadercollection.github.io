SAM BEADER COLLECTION - GITHUB UPLOAD PACK

HOW TO UPLOAD (first time, and any time something changes)
 1. Unzip this file on your computer. Open github.com/sambeadercollection/sambeadercollection.github.io
 2. Click  Add file > Upload files.
 3. Drag in EVERYTHING inside the unzipped folder (all files, the "images" folder and the ".github" folder).
    - Cannot see ".github"? Windows: View > Show hidden items.  Mac: press Command+Shift+Period.
 4. Click  Commit changes. Wait 1-2 minutes, then open https://sambeadercollection.github.io
 5. Later, when only the website changes, upload just the new index.html. GitHub rebuilds the feeds by itself.
 If the .github folder will not upload: Add file > Create new file, type the name
    .github/workflows/update-feed.yml   then paste the contents of update-feed.yml from this pack and commit.

FILES
 index.html           the website
 logo.png             SB monogram, transparent background
 profile-picture.jpg  SB monogram, 1080x1080, ready as a profile picture for Facebook, Instagram, TikTok, WhatsApp
 favicon.ico, favicon-192.png, apple-touch-icon.png   the small logo icons browsers and Google show next to the site name
 robots.txt, sitemap.xml   help search engines (Google, Bing and others) find the site
 products.csv         Meta feed (Facebook, Instagram, WhatsApp catalogue)
 tiktok-products.csv  TikTok catalogue feed
 feed.xml             RSS feed of new items for Mailchimp emails (feed-state.json remembers when each item was added)
 images/              one photo per product, used by the feeds
 generate_feed.py     rebuilds the feeds and images from index.html
 .github/workflows/update-feed.yml   runs generate_feed.py automatically on GitHub

AFTER UPLOADING
 Meta Commerce Manager: Catalog > Data sources > Data feed > Scheduled feed > https://sambeadercollection.github.io/products.csv (daily)
 TikTok Catalog Manager: data feed from URL  https://sambeadercollection.github.io/tiktok-products.csv (daily).
   Check TikTok's own template for the columns and currency it accepts for your country.
 Search engines: add the site to Google Search Console and Bing Webmaster Tools and submit https://sambeadercollection.github.io/sitemap.xml

MAILCHIMP  (already connected in index.html - your form address is set)
 Only needed if you ever change your Mailchimp form:
 1. Audience > Signup forms > Embedded forms: copy the form "action" address (https://xxxx.list-manage.com/subscribe/post?u=...&id=...).
 2. Open index.html, find  const MC='';  and paste the address between the quotes (or send it to Claude to do it). Upload index.html.
 3. Create > Email > Automated > "Share blog updates" (RSS): feed address  https://sambeadercollection.github.io/feed.xml
 Reviews and new subscribers are also emailed to sambeadercollection@gmail.com (through FormSubmit; confirm its first email once).
