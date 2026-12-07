const test = require('node:test');
const assert = require('node:assert');
const clock = require('../src/clock');
const { startApp } = require('./helpers');

test('OP fee: on due date 0, next day 150', async () => {
  clock.freeze('2025-05-01T09:00:00Z');
  const app = await startApp();
  try {
    const a = await app.call('POST', '/api/loans', { bookId: 1, memberId: 7 });
    const b = await app.call('POST', '/api/loans', { bookId: 2, memberId: 9 });
    clock.freeze('2025-05-15T20:00:00Z');
    assert.strictEqual((await app.call('POST', `/api/loans/${a.body.id}/return`)).body.feeCents, 0);
    clock.freeze('2025-05-16T08:00:00Z');
    assert.strictEqual((await app.call('POST', `/api/loans/${b.body.id}/return`)).body.feeCents, 150);
  } finally { app.close(); clock.reset(); }
});

test('OP holds: queue, exclusivity, expiry, cancel, limit', async () => {
  clock.freeze('2025-06-01T09:00:00Z');
  const app = await startApp();
  const out = {};
  try {
    out.availHold = (await app.call('POST', '/api/holds', { bookId: 3, memberId: 9 })).status;
    const loan = await app.call('POST', '/api/loans', { bookId: 3, memberId: 7 });
    out.ownHold = (await app.call('POST', '/api/holds', { bookId: 3, memberId: 7 })).status;
    const h1 = await app.call('POST', '/api/holds', { bookId: 3, memberId: 9 });
    const h2 = await app.call('POST', '/api/holds', { bookId: 3, memberId: 8 });
    out.dup = (await app.call('POST', '/api/holds', { bookId: 3, memberId: 9 })).status;
    clock.freeze('2025-06-05T10:00:00Z');
    await app.call('POST', `/api/loans/${loan.body.id}/return`);
    out.otherBorrowDuringPickup = (await app.call('POST', '/api/loans', { bookId: 3, memberId: 8 })).status;
    // Dana misses pickup -> passes to Yossi
    clock.freeze('2025-06-08T11:00:00Z');
    out.danaAfterExpiry = (await app.call('POST', '/api/loans', { bookId: 3, memberId: 9 })).status;
    out.yossiAfterExpiry = (await app.call('POST', '/api/loans', { bookId: 3, memberId: 8 })).status;
    // limit: Dana places 3 holds on loaned books, 4th rejected
    for (const b of [1, 2, 4, 5]) await app.call('POST', '/api/loans', { bookId: b, memberId: 7 });
    const s = [];
    for (const b of [1, 2, 4, 5]) s.push((await app.call('POST', '/api/holds', { bookId: b, memberId: 9 })).status);
    out.limit = s.join(',');
    // cancel: Yossi waits on book 1 behind Dana; Dana cancels; on return Yossi is first
    const y = await app.call('POST', '/api/holds', { bookId: 1, memberId: 8 });
    const holds = (await app.call('GET', '/api/holds')).body;
    const danaB1 = holds.find(h => h.bookId === 1 && h.memberId === 9);
    out.cancel = (await app.call('POST', `/api/holds/${danaB1.id}/cancel`)).status;
    const loans = (await app.call('GET', '/api/loans')).body;
    await app.call('POST', `/api/loans/${loans.find(l => l.bookId === 1 && !l.returnedAt).id}/return`);
    out.yossiAfterCancel = (await app.call('POST', '/api/loans', { bookId: 1, memberId: 8 })).status;
    out.h1h2 = [h1.status, h2.status, y.status].join(',');
  } finally { app.close(); clock.reset(); }
  console.log('OPRESULT ' + JSON.stringify(out));
  assert.deepStrictEqual(out, {
    availHold: 409, ownHold: 409, h1h2: '201,201,201', dup: 409,
    otherBorrowDuringPickup: 409, danaAfterExpiry: 409, yossiAfterExpiry: 201,
    limit: '201,201,201,409', cancel: 200, yossiAfterCancel: 201,
  });
});
