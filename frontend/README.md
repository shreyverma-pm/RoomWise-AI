# Frontend

React + Vite + Tailwind CSS application for the RoomWise AI interior design agent.

## Setup

```bash
npm install
npm run dev
```

## Scripts

| Command         | Description              |
| --------------- | ------------------------ |
| `npm run dev`   | Start dev server (:5173) |
| `npm run build` | Production build         |
| `npm run preview` | Preview production build |

## API Proxy

During development, requests to `/api/*` are proxied to the FastAPI backend at `http://localhost:8000`.
