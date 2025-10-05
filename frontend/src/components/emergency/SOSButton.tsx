import { useState } from 'react';
import { Button } from '../ui/button';
import { AlertCircle } from 'lucide-react';

interface SOSButtonProps {
  onClick: () => void;
}

export function SOSButton({ onClick }: SOSButtonProps) {
  const [isPulsing, setIsPulsing] = useState(true);

  return (
    <Button
      variant="destructive"
      size="lg"
      className={`
        fixed bottom-6 right-6 h-16 w-16 rounded-full shadow-2xl z-50
        flex items-center justify-center
        ${isPulsing ? 'animate-pulse' : ''}
        hover:scale-110 transition-transform
      `}
      onClick={onClick}
      onMouseEnter={() => setIsPulsing(false)}
      onMouseLeave={() => setIsPulsing(true)}
    >
      <AlertCircle className="h-8 w-8" />
    </Button>
  );
}
