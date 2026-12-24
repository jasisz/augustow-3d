import assert from 'node:assert/strict';
import test from 'node:test';

// A page with frames that the test draws itself.
const frames = [];
globalThis.requestAnimationFrame = callback => frames.push(callback);
const {pauseFrame, turns, watchInput} = await import('../src/turns.js');
const task = () => new Promise(resolve => setTimeout(resolve, 0));
const settle = async () => { for (let i = 0; i < 4; i++) await task(); };
const draw = () => { for (const callback of frames.splice(0)) callback(0); };

test('a turn goes on until its time is used up', async () => {
  let now = 0, pauses = 0;
  const turn = turns(8, {clock: () => now, pause: async () => { pauses++; }});
  now = 7;
  assert.equal(turn(), undefined);
  now = 8;
  await turn();
  assert.equal(pauses, 1);
  now = 15;
  assert.equal(turn(), undefined);     // the next turn began after the pause
});

test('after a press, work waits for the frame that answers it, and only for that one', async () => {
  const page = new EventTarget();
  watchInput(page);
  let done = false;
  await pauseFrame();                  // no touch: no frame needed
  assert.equal(frames.length, 0);
  page.dispatchEvent(new Event('pointerdown'));
  const turn = turns(1000);
  Promise.resolve(turn()).then(() => { done = true; });
  await settle();
  assert.equal(done, false);
  draw();
  await settle();
  assert.equal(done, true);
  await pauseFrame();
  assert.equal(frames.length, 0);
});

test('a drag does not hold the loading back', async () => {
  const page = new EventTarget();
  watchInput(page);
  page.dispatchEvent(new Event('pointermove'));
  await pauseFrame();
  assert.equal(frames.length, 0);
});
