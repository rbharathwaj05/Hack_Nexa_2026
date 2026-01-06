# FROGSS Next.js Frontend

This is the Next.js frontend UI for the FROGSS (Fast Response Optimized GenAI Sales System) project.

## Features

- ✅ **Modern Dashboard** - Sales analytics with real-time data from FROGSS backend
- ✅ **AI Chatbot** - Integrated with Gemini API for intelligent customer service
- ✅ **Voice Support** - Automatic text-to-speech with female voice (Web Speech API)
- ✅ **Sales Analytics** - Weekly, monthly, yearly reports with product-wise analysis
- ✅ **Delivery Tracking** - Monitor delivery status and handle customer queries

## Prerequisites

- Node.js 18+ and npm
- FROGSS Backend running on `http://127.0.0.1:8000`

## Installation

1. Install dependencies:
```bash
npm install
```

2. Configure environment variables (already set in `.env.local`):
```env
NEXT_PUBLIC_API_BASE_URL=http://127.0.0.1:8000
```

## Running the Frontend

### Development Mode

```bash
npm run dev
```

The frontend will start on `http://localhost:9002` (default Next.js port).

### Production Build

```bash
npm run build
npm start
```

## Integration with FROGSS Backend

The frontend communicates with the FROGSS FastAPI backend via REST API:

- **Chatbot**: `POST /message` - Send customer messages
- **Sales Analytics**: 
  - `GET /sales/weekly` - Weekly sales reports
  - `GET /sales/monthly` - Monthly sales reports
  - `GET /sales/yearly` - Yearly sales reports
  - `GET /sales/top-products` - Top selling products
- **Customer Service**: `GET /customer-service/greeting` - Get personalized greetings

## Voice Feature

The chatbot automatically uses the browser's Web Speech API to speak responses with a female voice. This works in all modern browsers without any additional setup.

## Project Structure

```
frontend-nextjs/
├── src/
│   ├── app/              # Next.js app router pages
│   │   ├── dashboard/    # Dashboard pages
│   │   │   ├── chatbot/  # AI chatbot page
│   │   │   └── page.tsx  # Main dashboard
│   ├── components/       # React components
│   │   ├── dashboard/    # Dashboard-specific components
│   │   └── ui/           # UI components (shadcn/ui)
│   ├── hooks/            # Custom React hooks
│   │   └── use-voice.ts  # Voice synthesis hook
│   └── lib/
│       └── api.ts        # API client for FROGSS backend
└── .env.local            # Environment variables
```

## Notes

- The frontend uses Next.js 15 with React 19
- UI components are from shadcn/ui
- Charts use Recharts library
- Voice synthesis uses browser's built-in Web Speech API
