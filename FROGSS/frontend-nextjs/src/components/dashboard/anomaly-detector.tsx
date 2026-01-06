'use client';

import { useState } from 'react';
import {
  Dialog,
  DialogContent,
  DialogDescription,
  DialogHeader,
  DialogTitle,
  DialogTrigger,
  DialogFooter,
} from '@/components/ui/dialog';
import { Button } from '@/components/ui/button';
import { runAnomalyDetection } from '@/app/actions';
import { Alert, AlertDescription, AlertTitle } from '../ui/alert';
import { Loader2, Zap } from 'lucide-react';
import { salesDataJson, deliveryDataJson } from '@/lib/data';

export function AnomalyDetector() {
  const [isOpen, setIsOpen] = useState(false);
  const [isLoading, setIsLoading] = useState(false);
  const [result, setResult] = useState<{
    anomaliesDetected: boolean;
    anomalyDescriptions: string[];
  } | null>(null);

  const handleDetection = async () => {
    setIsLoading(true);
    setResult(null);
    const detectionResult = await runAnomalyDetection(
      deliveryDataJson,
      salesDataJson
    );
    if (detectionResult.success) {
      setResult({
        anomaliesDetected: detectionResult.anomaliesDetected,
        anomalyDescriptions: detectionResult.anomalyDescriptions,
      });
    } else {
      setResult({
        anomaliesDetected: true,
        anomalyDescriptions: ['Failed to run anomaly detection.'],
      });
    }
    setIsLoading(false);
  };

  return (
    <Dialog open={isOpen} onOpenChange={setIsOpen}>
      <DialogTrigger asChild>
        <Button variant="outline">
          <Zap className="mr-2 h-4 w-4" />
          Detect Anomalies
        </Button>
      </DialogTrigger>
      <DialogContent className="sm:max-w-[425px]">
        <DialogHeader>
          <DialogTitle>Anomaly Detection</DialogTitle>
          <DialogDescription>
            The AI will analyze delivery and sales data to find unusual
            patterns.
          </DialogDescription>
        </DialogHeader>
        <div className="py-4">
          {isLoading ? (
            <div className="flex items-center justify-center rounded-lg border p-12">
              <Loader2 className="h-8 w-8 animate-spin text-primary" />
            </div>
          ) : result ? (
            <Alert
              variant={result.anomaliesDetected ? 'destructive' : 'default'}
            >
              <AlertTitle>
                {result.anomaliesDetected
                  ? `${result.anomalyDescriptions.length} Anomalies Found`
                  : 'No Anomalies Detected'}
              </AlertTitle>
              <AlertDescription>
                {result.anomaliesDetected ? (
                  <ul className="list-disc pl-5">
                    {result.anomalyDescriptions.map((desc, index) => (
                      <li key={index}>{desc}</li>
                    ))}
                  </ul>
                ) : (
                  'The system is operating within normal parameters.'
                )}
              </AlertDescription>
            </Alert>
          ) : (
            <div className="flex items-center justify-center rounded-lg border border-dashed p-12">
                <p className="text-sm text-muted-foreground">Click below to start detection.</p>
            </div>
          )}
        </div>
        <DialogFooter>
          <Button onClick={handleDetection} disabled={isLoading}>
            {isLoading ? (
              <>
                <Loader2 className="mr-2 h-4 w-4 animate-spin" />
                Analyzing...
              </>
            ) : (
              'Run Detection'
            )}
          </Button>
        </DialogFooter>
      </DialogContent>
    </Dialog>
  );
}
