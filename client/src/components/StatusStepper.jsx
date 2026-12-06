/**
 * COMPONENT : StatusStepper
 * OWNER     : Shorouk (suggested - change if the team reassigns)
 * PURPOSE   : Visual progress: received -> preparing -> ready -> picked_up.
 * PROPS     : status (string)
 * NOTES     : Highlight completed steps; show a separate 'Cancelled' look when status is 'cancelled'.
 *
 * STYLE     : Velora design (rules: docs/design/ui-guidelines.md). Reuse Velora's classes from
 *             src/styles; new CSS goes in src/styles/app.css with NEW class names.
 *
 * HOW TO FINISH: paste your code below and delete the PLACEHOLDER lines.
 * Keep the default export and the file name.
 */
import { Check } from "lucide-react";

const STEPS = [
  { key: "received", label: "Received" },
  { key: "preparing", label: "Preparing" },
  { key: "ready", label: "Ready" },
  { key: "picked_up", label: "Picked up" },
];

export default function StatusStepper({ status }) {
  if (status === "cancelled") {
    return <p className="track-cancelled">This order was cancelled.</p>;
  }

  const current = STEPS.findIndex((step) => step.key === status);
  return (
    <ol className="track-steps" aria-label="Order progress">
      {STEPS.map((step, index) => {
        const state =
          index < current ? "done" : index === current ? "current" : "todo";
        return (
          <li
            key={step.key}
            className={`track-step track-step--${state}`}
            aria-current={state === "current" ? "step" : undefined}
          >
            <span className="track-step-dot">
              {state === "done" ? (
                <Check size={16} aria-hidden="true" />
              ) : (
                index + 1
              )}
            </span>
            <span className="track-step-label">{step.label}</span>
          </li>
        );
      })}
    </ol>
  );
}
