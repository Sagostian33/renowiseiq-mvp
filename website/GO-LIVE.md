# Putting renowiseiq.com live (free, on Netlify)

Cost: £0. Netlify's Free plan needs no card. It includes a monthly allowance
("credits") that covers a small site like this many times over; if it were
ever used up, Netlify pauses the site until the next month rather than
charging you. Each time a change is published uses a little of the allowance.

Time: about 20 minutes, plus up to a few hours for the address to start working.

Before you start: this site must be merged into `main` on GitHub (the pull
request for the website).

## 1. Create the Netlify site

1. Go to https://app.netlify.com/signup and click **Sign up with GitHub**.
   Choose the **Free** plan if asked. Skip any team or survey questions.
2. Click **Add new project** (or "Add new site"), then **Import an existing project**.
3. Click **GitHub**. If GitHub asks, allow Netlify access to **only the
   `renowiseiq-mvp` repository**, then pick **renowiseiq-mvp** from the list.
4. On the settings screen check:
   - Branch to deploy: **main**
   - Base directory: leave empty
   - Build command: leave empty
   - Publish directory: **site**
   (These are also in `netlify.toml`, so they usually fill in by themselves.)
5. Click **Deploy**. After a minute you get an address like
   `something-random-123.netlify.app`. Open it and check the site looks right.
6. Optional: **Project configuration > Change project name** to `renowiseiq`
   so the address becomes `renowiseiq.netlify.app`.

## 2. Tell Netlify about your domain

1. In the Netlify site, open **Domain management** and click **Add a domain**.
2. Type `renowiseiq.com` and click **Verify**, then **Add domain**.
   Netlify adds `www.renowiseiq.com` too, and will send www visitors to
   renowiseiq.com.
3. Netlify shows "Awaiting External DNS". Click it to see the records to
   add. Note down:
   - the **A record** IP address for `renowiseiq.com` (Netlify shows it on
     screen; use that exact value), and
   - the **CNAME** target for `www` (your `....netlify.app` address).
   Do **not** choose "Set up Netlify DNS": that would move your whole domain
   and risk your email.

## 3. Add the records at Namecheap (careful: email lives here too)

1. Sign in at https://www.namecheap.com > **Domain List** > **Manage** next
   to renowiseiq.com > **Advanced DNS**.
2. **Take a screenshot of the Host Records list first**, so anything can be put back.
3. In **Host Records**, only look at rows whose Host is `@` or `www`:
   - Delete any **URL Redirect Record** or **A Record** with Host `@`.
   - Delete any **CNAME** with Host `www` (often `parkingpage.namecheap.com`).
   - **Do not touch** any TXT records (SPF, DKIM, `_dmarc`, `resend`, `send`,
     `_flutterflow...`), any MX records, or anything with Host `app`.
     Those run your email and app.renowiseiq.com.
4. Click **Add new record**:
   - Type **A Record**, Host `@`, Value = the IP from Netlify, TTL Automatic. Tick the green check.
5. Click **Add new record** again:
   - Type **CNAME Record**, Host `www`, Value = your `....netlify.app` address, TTL Automatic. Tick the green check.
6. Further down, check **Mail Settings** still says **Private Email**.

## 4. Turn on HTTPS

1. Back in Netlify > **Domain management**, wait until both domains show as
   working (often 10 to 30 minutes, sometimes a few hours).
2. Under **HTTPS**, click **Verify DNS configuration**, then
   **Provision certificate** if it hasn't started by itself.
3. Open https://renowiseiq.com and https://www.renowiseiq.com. Both should
   show the site with a padlock.
4. Send yourself a test email to support@renowiseiq.com to confirm mail still works.

## 5. Tell Google (free)

1. Go to https://search.google.com/search-console and click **Add property**.
2. Choose **Domain**, type `renowiseiq.com`, and copy the TXT value Google gives.
3. At Namecheap > Advanced DNS > **Add new record**: Type **TXT Record**,
   Host `@`, Value = Google's text. Save. (It sits alongside your other TXT records.)
4. Back in Search Console click **Verify**.
5. Open **Sitemaps**, enter `sitemap.xml`, click **Submit**.

## Changing the text later

Page text lives in `website/build.py`. After a change, run
`python3 website/build.py`, and merge the change into `main`. Netlify
publishes it automatically within a minute or two.
