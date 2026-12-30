# Screenshot capture guide (website)

Capture from **real devices or simulators** in **light** and **dark** mode (system theme). Export PNG; recommended width **1170px** (iPhone) or **1080px** (Android) for web.

Save under:

```
docs/assets/images/screenshots/light/
docs/assets/images/screenshots/dark/
```

Use consistent filenames in both folders.

---

## Consumer home page (`index.html`)

| Filename | Screen | What to show |
|----------|--------|----------------|
| `01-map-near-me.png` | `MapScreen` / Home tab **Near me** | Map, search bar, category selector, markers |
| `02-search-category.png` | `SearchBarWidget` / category open | User picking a category before search |
| `03-search-results.png` | Map after search | Multiple units on map; optional carousel/cards at bottom |
| `04-unit-detail-card.png` | `CombinedInfoCard` / carousel | Selected mobile unit summary on map |
| `05-business-tabs.png` | `BusinessAndRatingsScreen` | Tabs: Mobile unit reviews, **Business info**, Business reviews |
| `06-business-info.png` | `BusinessInfoScreen` | Name, description, contacts |
| `07-reviews.png` | `ReviewsScreen` | Star ratings and review list (guest or signed-in) |
| `04-track-unit.png` | `TrackingScreen` | Live tracking opened from shared link (optional) |

---

## Business owner guide

| Filename | Screen |
|----------|--------|
| `bo-01-drawer-sign-in.png` | App drawer — Google / Apple sign-in |
| `bo-02-onboard-business.png` | `BusinessCreateScreen` |
| `bo-03-business-tab.png` | Home — **Business** tab |
| `bo-04-units-list.png` | `MobileUnitsManagementScreen` |
| `bo-05-add-unit.png` | Add mobile unit FAB / form |
| `bo-03-invitation.png` | `MobileUnitInvitationScreen` — invitation code |

---

## Operator guide

| Filename | Screen |
|----------|--------|
| `op-01-redeem.png` | `MobileUnitRedeemScreen` |
| `op-02-my-unit-tab.png` | Home — **My Unit** / `MobileUnitScreen` |
| `op-02-start-sharing.png` | Start location sharing |
| `op-03-sharing-active.png` | Active sharing state |
| `op-05-share-link.png` | Share tracking link sheet |

---

## Tips

- Hide personal data and use demo/test businesses where possible.
- Crop status bar consistently; include one Android and one iOS set if the site shows both.
- Alt text for web: describe the user action, not only the screen name.
