import { cn } from "@/lib/utils";

type Step = {
  name: string;
  status: 'complete' | 'active' | 'pending';
};

type DeliveryProgressProps = {
  steps: Step[];
};

export function DeliveryProgress({ steps }: DeliveryProgressProps) {
  const activeStepIndex = steps.findIndex(step => step.status === 'active');
  const lastCompleteIndex = steps.findLastIndex(step => step.status === 'complete');
  const progressPercentage = activeStepIndex !== -1 
    ? (activeStepIndex / (steps.length - 1)) * 100
    : lastCompleteIndex === steps.length - 1 ? 100 : (lastCompleteIndex / (steps.length - 1)) * 100;

  return (
    <div className="relative w-full py-4">
      <div className="absolute left-0 top-1/2 h-0.5 w-full -translate-y-1/2 bg-transparent">
        <div 
          className="h-full bg-primary transition-all duration-500"
          style={{ width: `${progressPercentage}%` }}
        />
      </div>
      <div 
        className="absolute left-0 top-1/2 h-0.5 w-full -translate-y-1/2"
        style={{
          background: 'repeating-linear-gradient(to right, hsl(var(--border)), hsl(var(--border)) 4px, transparent 4px, transparent 8px)'
        }}
      />
      <div className="relative flex justify-between">
        {steps.map((step, index) => (
          <div key={index} className="z-10 flex flex-col items-center">
            <div
              className={cn(
                "flex h-6 w-6 items-center justify-center rounded-full border-2 bg-card transition-colors duration-300",
                step.status === 'complete' && 'border-primary bg-primary',
                step.status === 'active' && 'border-primary scale-110',
                step.status === 'pending' && 'border-border'
              )}
            >
              {step.status === 'complete' && (
                <svg
                  className="h-3 w-3 text-primary-foreground"
                  fill="none"
                  stroke="currentColor"
                  viewBox="0 0 24 24"
                >
                  <path
                    strokeLinecap="round"
                    strokeLinejoin="round"
                    strokeWidth="3"
                    d="M5 13l4 4L19 7"
                  />
                </svg>
              )}
              {step.status === 'active' && (
                <div className="h-2.5 w-2.5 rounded-full bg-primary" />
              )}
            </div>
            <p
              className={cn(
                "mt-2 text-xs text-center text-muted-foreground",
                (step.status === 'active' || step.status === 'complete') && 'text-foreground'
              )}
            >
              {step.name}
            </p>
          </div>
        ))}
      </div>
    </div>
  );
}
