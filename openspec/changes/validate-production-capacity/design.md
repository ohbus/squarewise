## Decisions

## #24

| Input | Baseline |
| --- | ---: |
| Registered users | 1,000,000 |
| Monthly active users | 350,000 |
| Daily active users | 100,000 |
| Peak-hour active users | 25,000 |
| Peak concurrent requests | 2,000 |
| Peak sustained request rate | 1,000 requests/s |
| 5-minute burst | 1,500 requests/s |
| Read/write mix | 90% / 10% |
| Notification events at peak | 100 events/s |
| Availability target | 99.9% monthly for public API |

The peak rate is an engineering starting point: it must be replaced with
observed traffic multiplied by a documented growth and burst factor. It does
not mean one million users are simultaneously online.

### Per-service acceptance targets

At the stated peak, with three or more application replicas per service:

| Surface | Sustained rate | p95 | p99 | Error rate |
| --- | ---: | ---: | ---: | ---: |
| Accounts REST | 150 req/s | <250 ms | <500 ms | <0.1% |
| Expense Core reads | 400 req/s | <400 ms | <800 ms | <0.1% |
| Expense Core writes | 50 req/s | <600 ms | <1,200 ms | <0.1% |
| Notifications REST | 100 req/s | <300 ms | <600 ms | <0.1% |
| BFF GraphQL | 300 req/s | <500 ms | <1,000 ms | <0.1% |

The rates sum to the modeled 1,000 requests/s. Authentication, upstream fanout,
database saturation, broker backlog, and JVM memory must remain below alert
thresholds throughout a 60-minute soak and a 1,500 requests/s 10-minute burst.

## Risk, compatibility and rollback

- Do not change public REST, GraphQL, event, persistence, or deployment contracts unless this issue explicitly requires it.
- Keep local checks distinct from production-like evidence.
- Rollback is a scoped revert of the issue’s implementation and documentation changes; do not close or mark dependent issues complete.
