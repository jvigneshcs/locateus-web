# How to use Locate Us — Mobile unit operator

**Page type:** `/guide/operator.html`  
**Audience:** **Operator** (driver or staff) who runs a mobile unit and shares **live location** with customers

---

## Overview

As a **mobile unit operator**, you:

1. **Sign in** to Locate Us.
2. **Redeem an invitation code** from your business owner.
3. Open **My Unit** and **start location sharing** while you are working.
4. Optionally **share a tracking link** so customers can follow your unit in the app.

Location is used **while the app is active** (foreground). The current app version does not request “always allow” background location for this flow.

---

## Before you start

- Install Locate Us.
- Obtain an **invitation code** from your business owner.
- Enable **location permission** when the app asks (while using the app).

---

## Step 1 — Sign in

1. Open the app **drawer**.
2. Tap **Sign in with Google** or **Sign in with Apple**.

---

## Step 2 — Redeem your invitation

1. In the drawer, tap **Redeem Mobile Unit invitation**.
2. Enter the **invitation code** from your business owner.
3. Optionally add **phone** or **WhatsApp** for the unit profile if prompted.
4. Submit and accept **Terms & Conditions** and **Privacy Policy** if shown on the form.
5. After success, your home screen includes a **My Unit** tab linked to your mobile unit.

![Redeem invitation](../assets/images/screenshots/light/op-01-redeem.png)

---

## Step 3 — Open My Unit

1. Go to the **My Unit** tab (or **Mobile Units** entry point shown for your account).
2. Review unit name and status.
3. Read any on-screen guidance about location sharing.

![My Unit tab](../assets/images/screenshots/light/op-02-my-unit-tab.png)

---

## Step 4 — Start sharing live location

1. When you begin operating (e.g. start your route), tap **Start** / **Share location** (wording on `MobileUnitScreen`).
2. Allow **location access while using the app** if not already granted.
3. Keep the app running while sharing if your workflow requires continuous updates (the app may keep the screen awake during active sharing sessions).

If sharing fails, check **Settings → Locate Us → Location** and try again.

![Start sharing](../assets/images/screenshots/light/op-02-start-sharing.png)  
![Sharing active](../assets/images/screenshots/light/op-03-sharing-active.png)

---

## Step 5 — Stop sharing

When you finish operating:

1. Return to **My Unit**.
2. Tap **Stop** location sharing.

Your live location will no longer update for customers until you start again.

---

## Step 6 — Share a tracking link with customers

While sharing (or from the unit screen when available):

1. Tap **Share tracking link** (or similar).
2. Send the link through SMS, WhatsApp, or other apps.

**Today (custom scheme):**

```
locateus://track?mobile_unit_id=YOUR_UNIT_ID
```

**Planned (custom domain):**

```
https://[DOMAIN]/track?mobile_unit_id=YOUR_UNIT_ID
```

Customers with Locate Us installed can open the link to follow your unit. See [SITE_PLAN.md](../SITE_PLAN.md) for domain migration.

![Share link](../assets/images/screenshots/light/op-05-share-link.png)

---

## Privacy reminder

While sharing is on, your **precise GPS location** is sent to Locate Us servers and **visible to other app users** on the map and in tracking. Only share location when you intend to be publicly discoverable for business purposes.

---

## Operator responsibilities

- Use invitation codes only for units you are authorized to operate.
- Do not spoof or falsify location.
- Follow your business owner’s policies and local laws.
- Full terms: [Terms & Conditions](../terms-and-conditions.md)

---

## Get help

- Business setup: [Business owner guide](./how-to-business-owner.md)
- Privacy: [Privacy Policy](../privacy-policy.md)
- Support: **[CONTACT_EMAIL]**
