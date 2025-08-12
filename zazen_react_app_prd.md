# 📋 Zazen System — React Tester App PRD

**Version:** 1.4\
**Last Updated:** July 27, 2025\
**Audience:** Frontend Devs, QA, PMs

---

## 📌 1. Objective

To build a modern, modular React frontend for electric outboard motor testing. Testers can create trips, input test parameters, and view real-time dashboards. UI will be responsive across mobile, tablet, and desktop using **Tailwind CSS** and **shadcn/ui**. **Axios** will be used for all API integrations.

---

## 🧱 2. System Architecture

| Layer       | Tech                          |
| ----------- | ----------------------------- |
| Frontend    | React (Vite preferred)        |
| State Mgmt  | React Query + Context API     |
| Styling     | **Tailwind CSS + shadcn/ui**  |
| Charts      | Recharts                      |
| HTTP Client | **Axios**                     |
| Routing     | React Router v6               |
| Deployment  | Netlify / Vercel              |
| Auth        | ❌ None                        |
| Backend     | Flask API (Supabase Postgres) |

---

## 🔌 3. API Integration

| Page / Feature        | Method | Endpoint                          | Description                   |
| --------------------- | ------ | --------------------------------- | ----------------------------- |
| Trip Creation         | POST   | `/api/create-trip`                | Create a new trip             |
| List Trips            | GET    | `/api/trips`                      | Get all trips                 |
| Submit Tester Data    | POST   | `/api/test-meta`                  | Save test form                |
| Submit Env Data       | POST   | `/api/environment`                | Save environment inputs       |
| Submit GPS Log        | POST   | `/api/gps-log`                    | Save GPS log                  |
| Submit Performance    | POST   | `/api/performance`                | Save final trip metrics       |
| ESP Data Ingest       | POST   | `/api/esp-data`                   | (Handled by ESP8266 directly) |
| Merged Trip Dashboard | GET    | `/api/latest-merged?trip_id=<id>` | View merged trip data         |

---

## 🖼️ 4. UI Pages & Components

### Pages

- `/trips` — View + create trips
- `/trip/:id/form` — Input all test sections
- `/trip/:id/dashboard` — Real-time trip metrics

### Components

| Component          | Purpose                    |
| ------------------ | -------------------------- |
| `TripListTable`    | Display all trips          |
| `CreateTripForm`   | Form for new trip creation |
| `TesterForm`       | Boats, load, throttle data |
| `EnvironmentForm`  | Water flow, wind, temp     |
| `GPSLogForm`       | Optional manual GPS entry  |
| `PerformanceForm`  | Speed, energy used, time   |
| `DashboardMetrics` | Current live stats view    |
| `SpeedChart`       | Speed vs time graph        |
| `EnergyChart`      | Energy vs distance graph   |

---

## 🎨 5. UI Design & Responsiveness

### Tailwind CSS

- Utility-first, responsive layout
- Dark mode support via Tailwind config
- Consistent spacing, color tokens, and elevation

### shadcn/ui

- Themeable UI components
- Accessible, pre-styled cards, tabs, buttons, inputs

### Responsiveness Guide

- **Mobile:** Single-column, stacked layout. Key cards & buttons full-width.
- **Tablet:** Two-column layouts for forms, side panels on dashboard
- **Desktop:** Three-column grids where applicable, persistent nav bar

## 📊 6. Dashboard Metrics

Pulled from `/api/latest-merged?trip_id=<id>`:

| Metric            | Source        | Display Type         |
| ----------------- | ------------- | -------------------- |
| Voltage, Current  | ESP           | Realtime Value       |
| Speed, RPM        | ESP           | Live Chart           |
| Motor Temperature | ESP           | Value + Warning Chip |
| Boats, Load       | Tester Form   | Static Label         |
| Water Flow, Wind  | Environment   | Label / Gauge        |
| Energy Used       | Performance   | Value Chip           |
| GPS Path          | GPS Log       | Route Graph (future) |
| Petrol Comparison | Local Metrics | Side-by-side numbers |

---

## 📄 7. Form Sections

### Trip Creation

- Boat ID
- Motor Type
- Operator Name
- Test Start Time (autofilled)
- API: `POST /api/create-trip`

### Tester Form

- Number of Boats
- Load Weight (kg)
- Throttle Level (0-100%)
- Gear Mode
- API: `POST /api/test-meta`

### Environmental Form

- Water Flow Rate
- Wind Speed & Direction
- Water Temp (°C)
- Air Temp (°C)
- API: `POST /api/environment`

### GPS Form

- Coordinates [lat, lon]
- Timestamp
- API: `POST /api/gps-log`

### Performance Summary

- Max Speed (knots)
- Total Distance (km)
- Energy Used (Wh)
- API: `POST /api/performance`

---

## 🧩 8. User Flow

### Complete Trip Test Flow

1. Open `/trips`, click **New Trip**
2. Enter details in **Trip Form** → auto redirects
3. Fill **Tester**, **Environment**, **GPS**, and **Performance** sections
4. ESP8266 streams sensor data to backend every few seconds
5. Tester opens `/trip/:id/dashboard` → View stats
6. Data auto-polls every 5s using Axios interval hook

---

## 🗃️ 9. Folder Structure

```
src/
├── components/          # UI: Cards, Dialogs, Tabs, etc.
├── pages/               # Routes: Trips, Form, Dashboard
├── forms/               # Form views
├── lib/                 # Axios client, theme config
├── hooks/               # useTrip, useLatestMerged, etc.
├── context/             # Trip context, global states
└── App.jsx              # Router and layout
```

---

## 🗓️ 10. Timeline

| Phase                     | Duration |
| ------------------------- | -------- |
| Init Tailwind + shadcn/ui | 1 Day    |
| Trip & Form Pages         | 2 Days   |
| Dashboard + Charts        | 2 Days   |
| QA + Responsive Polish    | 1 Day    |

---

## 🔄 11. Future Extensions

- Export Trip Report (PDF)
- Live route overlay with Leaflet.js
- Offline mode (PWA)
- ESP alerts (low voltage, overheat)
- Fuel-equivalent comparison panel

