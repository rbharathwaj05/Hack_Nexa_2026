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

export const api = {
    // Sales endpoints
    getWeeklySales: async (weeks_back: number = 4): Promise<SalesData> => {
        const res = await fetch(`${API_BASE}/sales/weekly?weeks_back=${weeks_back}`);
        if (!res.ok) throw new Error('Failed to fetch weekly sales');
        return res.json();
    },

    getMonthlySales: async (months_back: number = 12): Promise<SalesData> => {
        const res = await fetch(`${API_BASE}/sales/monthly?months_back=${months_back}`);
        if (!res.ok) throw new Error('Failed to fetch monthly sales');
        return res.json();
    },

    getYearlySales: async (years_back: number = 3): Promise<SalesData> => {
        const res = await fetch(`${API_BASE}/sales/yearly?years_back=${years_back}`);
        if (!res.ok) throw new Error('Failed to fetch yearly sales');
        return res.json();
    },

    getTopProducts: async (limit: number = 10, metric: string = 'revenue') => {
        const res = await fetch(`${API_BASE}/sales/top-products?limit=${limit}&metric=${metric}`);
        if (!res.ok) throw new Error('Failed to fetch top products');
        return res.json();
    },

    // Customer service endpoints
    getGreeting: async (name: string, gender: string) => {
        const res = await fetch(`${API_BASE}/customer-service/greeting?customer_name=${encodeURIComponent(name)}&gender=${encodeURIComponent(gender)}`);
        if (!res.ok) throw new Error('Failed to get greeting');
        return res.json();
    },

    getVoiceGreeting: async (name: string, gender: string): Promise<Blob> => {
        const res = await fetch(`${API_BASE}/customer-service/voice-greeting?customer_name=${encodeURIComponent(name)}&gender=${encodeURIComponent(gender)}`);
        if (!res.ok) throw new Error('Failed to get voice greeting');
        return res.blob();
    },

    explainDelay: async (data: CustomerServiceRequest) => {
        const res = await fetch(`${API_BASE}/customer-service/explain-delay`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data),
        });
        if (!res.ok) throw new Error('Failed to explain delay');
        return res.json();
    },

    getVoiceResponse: async (data: CustomerServiceRequest): Promise<Blob> => {
        const res = await fetch(`${API_BASE}/customer-service/voice-response`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data),
        });
        if (!res.ok) throw new Error('Failed to get voice response');
        return res.blob();
    },
};
