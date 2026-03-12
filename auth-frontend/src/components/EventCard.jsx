export default function EventCard({ event }) {
  return (
    <div className="event-card">
      <div className="event-header">
        <span className="company">{event.company}</span>
        <span className="confidence">
          {event.confidence.toFixed(2)}
        </span>
      </div>

      <div className="event-title">
        {event.event}
      </div>

      <div className="event-footer">
        🌍 {event.region}
      </div>
    </div>
  );
}
