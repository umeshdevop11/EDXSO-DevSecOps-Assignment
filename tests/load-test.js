import http from 'k6/http';
import { check, sleep } from 'k6';
export const options = {
  vus: 50, duration: '30s',
  thresholds: { http_req_failed: ['rate<0.05'], http_req_duration: ['p(95)<1000'] },
};
export default function () {
  const payload = JSON.stringify({duration_seconds:30});
  const res = http.post('http://localhost:8000/api/generate',payload,{
    headers:{'Content-Type':'application/json','X-User-ID':`load-user-${__VU}`}
  });
  check(res, {'accepted or credit-limited': r => r.status===202 || r.status===402});
  sleep(1);
}
