SAM BEADER COLLECTION - COMPLETE WEBSITE PACK (tested as a full working site)

WHAT IS INSIDE (everything the website needs)
 index.html            the website (loads products from products.json)
 products.json         the product list (32 products)
 images/               36 product photos  <- MUST be a folder called images
 admin.html            your private product manager (add / edit / delete products yourself)
 check.html            a self-check page: tells you what is missing or in the wrong place
 logo.png, profile-picture.jpg, favicon.ico, favicon-192.png, apple-touch-icon.png    your SB logo
 robots.txt, sitemap.xml                                help Google and Bing find the site
 products.csv, tiktok-products.csv, feed.xml, feed-state.json    product lists for Meta, TikTok and Mailchimp (rebuilt automatically)
 generate_feed.py and .github/workflows/update-feed.yml        the automatic rebuild

UPLOADING FROM A PHONE (the phone uploader cannot upload folders - use these steps)
 1. Download the zip. In the Files app tap it > Extract.
 2. Open github.com/sambeadercollection/sambeadercollection.github.io > Add file > Upload files.
    Choose ALL the loose files of the extracted folder (everything except the images folder and the .github folder):
    index.html, products.json, admin.html, check.html, logo.png, profile-picture.jpg, favicon.ico, favicon-192.png,
    apple-touch-icon.png, robots.txt, sitemap.xml, products.csv, tiktok-products.csv, feed.xml, feed-state.json, generate_feed.py.
    Commit changes.
 3. Make the images folder:  Add file > Create new file. In the name box type   images/keep.txt   (typing the slash makes the folder).
    Type any letter in the file and Commit changes.
 4. Open the new images folder > Add file > Upload files > choose ALL 36 photos from the extracted images folder > Commit changes.
    (If it stops at fewer files, upload them again in two batches.)
 5. Make the automatic update:  Add file > Create new file. Name box:   .github/workflows/update-feed.yml
    Paste the contents of update-feed.yml (it is also attached separately). Commit changes.
 6. Wait 2 minutes, then open  https://sambeadercollection.github.io/check.html  - it must show all green ticks.

UPLOADING FROM A COMPUTER
 Unzip, open the repository, Add file > Upload files, drag in EVERYTHING (including the images and .github folders), Commit changes.

IF YOU KEEP YOUR OLD REPOSITORY
 Delete the loose SB-....jpg photos in the main folder and sam-beader-github-upload.zip (they are not used).
 On a computer: open the repository and press the full stop (.) key, select the files in the left list (Ctrl/Shift click), press Delete, then Source Control > Commit.
 On a phone you must delete them one at a time (open file > three dots > Delete file).
 The old README.md can stay.

IF YOU DELETE AND CREATE A NEW REPOSITORY
 1. First keep a copy of this zip on your phone.
 2. Old repository > Settings > scroll to the bottom > Delete this repository (type its name to confirm).
 3. Create a new repository named EXACTLY:  sambeadercollection.github.io   - Public. Tick "Add a README file".
 4. Do the upload steps above.
 5. Repository Settings > Pages: Source = "Deploy from a branch", Branch = main, folder = / (root). Save.
 6. Make a NEW access token for admin.html (old tokens belonged to the old repository) - see below.

ADDING PRODUCTS YOURSELF (admin.html)
 Open https://sambeadercollection.github.io/admin.html  (hidden from Google; keep the link private).
 One-time token: GitHub > profile picture > Settings > Developer settings > Personal access tokens > Fine-grained tokens > Generate new token.
  Name: Product Manager. Expiration: 1 year. Repository access: Only select repositories > sambeadercollection.github.io.
  Permissions > Repository permissions > Contents: Read and write.  Generate, COPY the token, paste it on admin.html and press Connect.
 Add a product with name, description, price and 1 to 3 photos. Price formats:  Ksh 1,500   or   Standard=Ksh 899; With name embedded=Ksh 999
 It shows on the website 1 to 2 minutes later. Keep the token private.

AFTER IT WORKS
 Meta Commerce Manager > Catalog > Data sources > Data feed > Scheduled feed > https://sambeadercollection.github.io/products.csv (daily)
 TikTok Catalog Manager > data feed from URL > https://sambeadercollection.github.io/tiktok-products.csv (daily)
 Mailchimp is already connected. New-item emails: Create > Email > Automated > Share blog updates (RSS) > https://sambeadercollection.github.io/feed.xml
 Google Search Console and Bing Webmaster Tools: add the site and submit https://sambeadercollection.github.io/sitemap.xml
