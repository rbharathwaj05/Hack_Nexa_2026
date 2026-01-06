import Image from 'next/image';
import { DashboardHeader } from '@/components/dashboard-header';
import {
  Card,
  CardContent,
  CardDescription,
  CardHeader,
  CardTitle,
} from '@/components/ui/card';
import { deliveries, products } from '@/lib/data';
import { Badge } from '@/components/ui/badge';
import { DeliveryProgress } from '@/components/delivery-progress';
import { PlaceHolderImages } from '@/lib/placeholder-images';
import type { Product } from '@/lib/types';
import {
    Avatar,
    AvatarFallback,
    AvatarImage,
  } from "@/components/ui/avatar"

function getProductDetails(productIds: string[]): Product[] {
  return productIds
    .map((id) => products.find((p) => p.id === id))
    .filter((p): p is Product => p !== undefined);
}

function getProductImage(productImage: string) {
    return PlaceHolderImages.find((img) => img.id === productImage)?.imageUrl || '';
}

const statusVariantMap: { [key: string]: 'default' | 'secondary' | 'destructive' | 'outline' } = {
  IN_TRANSIT: 'default',
  DELIVERED: 'secondary',
  SHIPPED: 'outline',
  PENDING: 'destructive',
};

export default function DeliveriesPage() {
  return (
    <div className="flex min-h-svh w-full flex-col">
      <DashboardHeader title="Real-time Delivery Tracking" />
      <main className="flex-1 space-y-4 p-4 md:p-8">
        <div className="space-y-6">
          {deliveries.map((delivery) => {
            const deliveryProducts = getProductDetails(delivery.productIds);
            return (
              <Card key={delivery.id}>
                <CardHeader className="flex-row items-center justify-between space-y-0">
                  <div>
                    <CardTitle className='text-lg'>Order {delivery.id}</CardTitle>
                    <CardDescription>
                      Customer: {delivery.customer} &bull; Via: {delivery.provider}
                    </CardDescription>
                  </div>
                  <Badge variant={statusVariantMap[delivery.status] || 'default'}>
                    {delivery.status.replace('_', ' ')}
                  </Badge>
                </CardHeader>
                <CardContent className="space-y-4">
                  <div className="flex space-x-4">
                    {deliveryProducts.map(p => (
                        <Avatar key={p.id} className='h-16 w-16 rounded-md'>
                            <AvatarImage src={getProductImage(p.image)} alt={p.name} data-ai-hint="product image" />
                            <AvatarFallback>{p.name.substring(0, 2)}</AvatarFallback>
                        </Avatar>
                    ))}
                  </div>
                  <DeliveryProgress steps={delivery.steps} />
                </CardContent>
              </Card>
            );
          })}
        </div>
      </main>
    </div>
  );
}
