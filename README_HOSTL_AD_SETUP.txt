HOSTL AD UPDATE — DECEMBER 18, 2026

HOSTL-owned promotions
- A HOSTL family-book video ad is shown every time the player presses Play to begin a run.
- The first revive in each run now shows a HOSTL family-book video ad before requesting the free revive.
- The current ad overlay behavior is preserved: the Skip button becomes available after 5 seconds; ending the video or using the available Skip button completes the HOSTL promotion.
- The server records the first-party free revive claim per account and run ID. Further revives in that run continue to cost Gold Cubits.
- Existing book destination, ad creative, home-page book promotions, and account/session flow are preserved.

Google AdSense
- The supplied AdSense Auto Ads loader and publisher meta tag were already present in public/index.html. They were preserved and NOT duplicated.
- Auto Ads activation, format selection, excluded areas, and excluded pages are controlled in the parent-managed AdSense account; source code alone cannot turn on those dashboard settings.
- Ordinary AdSense content ads should not be placed over the active game interface or close to game controls. Google's H5 Games Ads product is the separate option for supported in-game interstitial/rewarded formats.
- No Google ad is used to grant a revive or any other in-game reward.

Important implementation note
- The first-party revive is limited server-side to one claim for a given account/run ID. The server does not independently measure video playback; the browser calls the authorization endpoint after the HOSTL video overlay reports completion. This is a first-party promotional flow, not a Google rewarded-ad proof.
- Live AdSense serving, parent account settings, Firebase persistence, and production gameplay were not tested from this archive.
