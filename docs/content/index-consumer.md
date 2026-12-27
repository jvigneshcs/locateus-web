# Locate Us — Find mobile businesses near you

**Page type:** Website home (`index.html`)  
**Audience:** End users / consumers  
**Tone:** Simple, task-focused — not every feature in the app

---

## Hero

### Headline

**Discover mobile businesses on a live map**

### Subhead

Locate Us helps you find food trucks, delivery vans, and other **mobile businesses** near your current location. See where they are now, open business details, and read ratings from other customers.

### Primary actions (when stores are live)

- Download on the App Store
- Get it on Google Play

### Secondary links

- [Privacy Policy](./privacy-policy.md)
- [Terms & Conditions](./terms-and-conditions.md)
- [Guide for business owners](./how-to-business-owner.md)
- [Guide for mobile unit operators](./how-to-operator.md)

---

## What you can do without signing in

- Open the app and go to the **Near me** map (default home tab).
- Allow **location while using the app** so the map can center on you and search nearby.
- Browse mobile units, view **business information**, and read **reviews**.
- Open a **shared tracking link** to follow a specific unit (if someone shared a link with you).

Signing in is needed if you want to **write or edit a review**.

---

## How to use Locate Us (consumer)

### Step 1 — Open the map

When you launch Locate Us, you land on the **Near me** screen: a map with a search area at the top.

![Light: map home](../assets/images/screenshots/light/01-map-near-me.png)  
![Dark: map home](../assets/images/screenshots/dark/01-map-near-me.png)

*Replace image paths when building HTML.*

### Step 2 — Choose a category and search

1. Tap the **search bar** at the top of the map.
2. Select a **category** (for example food, services — categories depend on what is configured in the app).
3. Run the search. The app uses your **current location** to find mobile units in the area.
4. If you move the map, you may see **Search this area** — tap it to refresh results for the visible map region.

![Category search](../assets/images/screenshots/light/02-search-category.png)

### Step 3 — Pick a mobile unit on the map

- Units appear as **markers** on the map.
- Tap a marker or swipe through the **cards** at the bottom to highlight a unit.
- Each card shows a summary of the mobile unit and its business.

![Search results](../assets/images/screenshots/light/03-search-results.png)

### Step 4 — View details, business info, and reviews

Tap a unit to open **details**. You will see tabs similar to:

| Tab | Content |
|-----|---------|
| Mobile unit reviews | Star ratings and reviews for that unit |
| **Business info** | Business name, description, website, phone, email, WhatsApp (when provided) |
| Business reviews | Ratings and reviews for the overall business |

From **Business info** you can contact the business using your phone’s dialer, email, or WhatsApp apps.

![Business tabs](../assets/images/screenshots/light/05-business-tabs.png)  
![Business info](../assets/images/screenshots/light/06-business-info.png)

### Step 5 — Optional: follow a shared link

If a business shares a **tracking link** with you, opening it in Locate Us takes you to a **tracking** view for that mobile unit so you can follow its live location while it is sharing.

---

## Location permission

Locate Us asks for location **while you use the app** to show nearby results and center the map. You can change this anytime in your device **Settings**.

We do not use “always on” background location for consumer browsing in the current app version.

---

## Reviews

- **Read** reviews without an account.
- **Write or edit** a review: open the app menu (drawer), sign in with **Google** or **Sign in with Apple**, then return to the reviews tab for the business or unit.

![Reviews](../assets/images/screenshots/light/07-reviews.png)

---

## Ads

The app may show **banner advertisements** (Google Mobile Ads). Ad personalization is controlled by your device and Google account settings.

---

## Need help?

- Business owners: see [How to use Locate Us as a business owner](./how-to-business-owner.md).
- Drivers / operators: see [How to use Locate Us as a mobile unit operator](./how-to-operator.md).
- Privacy questions: [Privacy Policy](./privacy-policy.md) — contact **[CONTACT_EMAIL]**.

---

## HTML builder notes

- Include viewport meta, theme CSS, header/footer from [SITE_PLAN.md](../SITE_PLAN.md).
- Use `<picture>` or theme-specific classes for light/dark screenshot pairs.
- Do not embed analytics unless product owner approves.
