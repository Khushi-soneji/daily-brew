## How I would release this safely on a live online store

1. **Preview first.** Build the template as a separate theme or preview URL (for example a duplicate theme on Shopify, or a staging site). Real customers never see it until it is checked.
2. **Test before going live.** Open it on a real phone and on a 375 px screen. Check both products, the banner inside and outside its dates, and that prices match the store's product catalog.
3. **Release to a small group first.** Show the new page to about 10% of visitors (or one product only) and watch for broken pages, slow loading, and a drop in add-to-cart clicks.
4. **Keep the old page ready.** The old theme or page stays published in the background. If anything breaks, switching back is one click and takes under a minute.
5. **Easy undo for content.** Since content lives in JSON files kept in Git, a bad price or banner can be undone by reverting that one file.
6. **Offer dates.** The banner turns on and off by itself from its config dates, so nobody has to remember to remove it at midnight.