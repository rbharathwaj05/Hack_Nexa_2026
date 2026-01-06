const API_BASE = 'http://localhost:8000';

export interface SalesData {
    period: string;
    total_revenue: number;
    total_orders: number;
    total_quantity: number;
    avg_order_value: number;
    data: Array<{
        week_label?: string;
        month?: string;
        year?: number;
        total_amount: number;
        transaction_id: number;
        quantity: number;
    }>;
    product_wise?: Array<{
        product_id: string;
        product_name: string;
        total_revenue: number;
        total_quantity: number;
        order_count: number;
    }>;
}

export interface CustomerServiceRequest {
    order_id: string;
    customer_name: string;
    customer_gender: 'Male' | 'Female';
    delay_reason: string;
    expected_delivery: string;
}

// --- MOCK DATA FOR VERCEL DEMO (Used when backend is offline) ---
const MOCK_WEEKLY_SALES: SalesData = {
    period: 'Weekly',
    total_revenue: 145000,
    total_orders: 68,
    total_quantity: 142,
    avg_order_value: 2132,
    data: [
        { week_label: 'Week 1', total_amount: 32000, transaction_id: 1, quantity: 30 },
        { week_label: 'Week 2', total_amount: 38000, transaction_id: 2, quantity: 38 },
        { week_label: 'Week 3', total_amount: 29000, transaction_id: 3, quantity: 29 },
        { week_label: 'Week 4', total_amount: 46000, transaction_id: 4, quantity: 45 },
    ]
};

const MOCK_MONTHLY_SALES: SalesData = {
    period: 'Monthly',
    total_revenue: 1250000,
    total_orders: 580,
    total_quantity: 1200,
    avg_order_value: 2155,
    data: Array.from({ length: 6 }, (_, i) => ({
        month: ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'][i],
        total_amount: 150000 + Math.random() * 50000,
        transaction_id: i,
        quantity: 150 + Math.floor(Math.random() * 50)
    }))
};

export const api = {
    // Sales endpoints
    getWeeklySales: async (weeks_back: number = 4): Promise<SalesData> => {
        try {
            const res = await fetch(`${API_BASE}/sales/weekly?weeks_back=${weeks_back}`);
            if (!res.ok) throw new Error('API Error');
            return await res.json();
        } catch (error) {
            console.warn('⚠️ Backend unreachable. Using MOCK data for Weekly Sales.');
            return MOCK_WEEKLY_SALES;
        }
    },

    getMonthlySales: async (months_back: number = 12): Promise<SalesData> => {
        try {
            const res = await fetch(`${API_BASE}/sales/monthly?months_back=${months_back}`);
            if (!res.ok) throw new Error('API Error');
            return await res.json();
        } catch (error) {
            console.warn('⚠️ Backend unreachable. Using MOCK data for Monthly Sales.');
            return MOCK_MONTHLY_SALES;
        }
    },

    getYearlySales: async (years_back: number = 3): Promise<SalesData> => {
        try {
            const res = await fetch(`${API_BASE}/sales/yearly?years_back=${years_back}`);
            if (!res.ok) throw new Error('API Error');
            return await res.json();
        } catch (error) {
            console.warn('⚠️ Backend unreachable. Using MOCK data for Yearly Sales.');
            return {
                ...MOCK_MONTHLY_SALES,
                period: 'Yearly',
                data: [
                    { year: 2023, total_amount: 5200000, transaction_id: 1, quantity: 4000 },
                    { year: 2024, total_amount: 6800000, transaction_id: 2, quantity: 5100 },
                    { year: 2025, total_amount: 7500000, transaction_id: 3, quantity: 5800 }
                ]
            };
        }
    },

    getTopProducts: async (limit: number = 10, metric: string = 'revenue') => {
        try {
            const res = await fetch(`${API_BASE}/sales/top-products?limit=${limit}&metric=${metric}`);
            if (!res.ok) throw new Error('API Error');
            return await res.json();
        } catch (error) {
            return [
                { product_name: 'Vintage Leather Jacket', total_revenue: 54000 },
                { product_name: 'Summer Floral Dress', total_revenue: 42000 },
                { product_name: 'Classic Denim Jeans', total_revenue: 38000 },
                { product_name: 'Canvas Sneakers', total_revenue: 31000 },
                { product_name: 'Aviator Sunglasses', total_revenue: 25000 }
            ];
        }
    },

    // Customer service endpoints
    getGreeting: async (name: string, gender: string) => {
        try {
            const res = await fetch(`${API_BASE}/customer-service/greeting?customer_name=${encodeURIComponent(name)}&gender=${encodeURIComponent(gender)}`);
            if (!res.ok) throw new Error('API Error');
            return await res.json();
        } catch (error) {
            // Return realistic greeting based on time of day
            const hour = new Date().getHours();
            const timeGreeting = hour < 12 ? 'Good Morning' : (hour < 18 ? 'Good Afternoon' : 'Good Evening');
            return {
                greeting: `${timeGreeting}, ${name}! Welcome to FROGSS.`,
                context: `Time: ${new Date().toLocaleTimeString()}`
            };
        }
    },

    getVoiceGreeting: async (name: string, gender: string): Promise<Blob> => {
        try {
            const res = await fetch(`${API_BASE}/customer-service/voice-greeting?customer_name=${encodeURIComponent(name)}&gender=${encodeURIComponent(gender)}`);
            if (!res.ok) throw new Error('API Error');
            return await res.blob();
        } catch (error) {
            console.warn('Backend unavailable for voice. Returning silent blob.');
            return new Blob([], { type: 'audio/mp3' });
        }
    },

    explainDelay: async (data: CustomerServiceRequest) => {
        try {
            const res = await fetch(`${API_BASE}/customer-service/explain-delay`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(data),
            });
            if (!res.ok) throw new Error('API Error');
            return await res.json();
        } catch (error) {
            console.warn('Using mock response for delay explanation');
            return { response: `I understand, ${data.customer_name}. The delay for order ${data.order_id} is due to unusual demand. We expect delivery by tomorrow.` };
        }
    },

    getVoiceResponse: async (data: CustomerServiceRequest): Promise<Blob> => {
        try {
            const res = await fetch(`${API_BASE}/customer-service/voice-response`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(data),
            });
            if (!res.ok) throw new Error('API Error');
            return await res.blob();
        } catch (error) {
            return new Blob([], { type: 'audio/mp3' });
        }
    },
};
