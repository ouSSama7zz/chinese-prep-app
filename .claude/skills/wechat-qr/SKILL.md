---
name: wechat-qr
description: Replace the WeChat group QR code in the app. Use when the owner sends a new QR screenshot (about every 7 days).
---
1. Crop the screenshot to the QR code only, with a small margin. Never include the group photo: it shows the members' faces and the repo is public.
2. Save it as `wechat/group.png`.
3. `pip install zxing-cpp pillow` and check that the crop decodes, also when resized to 300 px, that the text equals the one in the original screenshot, and that it differs from the old code.
4. `wechat/group.json`: set `until` (YYYY-MM-DD) to the date written under the QR ("Valid until 1/2" = 2 January). After that day the button hides by itself.
5. Test: the welcome card appears and its QR scans on `until`; the button is gone the day after.
6. Use the release skill. Tell the owner the date the next code is needed.
