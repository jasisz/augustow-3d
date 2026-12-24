// SPDX-License-Identifier: GPL-3.0-or-later
// Loading work in short turns, so that a touch is answered at once (game/README.md, "Answer a touch first").
// A touch is answered when the next frame is on the screen. While the map loads, one long task, or several short ones
// that follow each other without a frame between them, keep that frame waiting. So long work asks for a turn every few
// milliseconds, and after a press, a release or a key every turn waits until the frame that answers it has been drawn.
import {requestFrame} from './gpu-upload.js';

let unanswered = false;
// After the next frame has gone to the screen: a task of its own behind that frame.
const drawn = () => new Promise(resolve => requestFrame(() => setTimeout(resolve, 0)));
const yieldTurn = () => globalThis.scheduler?.yield ? globalThis.scheduler.yield() : new Promise(resolve => setTimeout(resolve, 0));

// Drags are left out: they send a move for every frame, and the city would stop loading under the finger.
export function watchInput(target = globalThis) {
  const answer = () => {
    if (unanswered) return;
    unanswered = true;
    drawn().then(() => { unanswered = false; });
  };
  for (const type of ['pointerdown', 'pointerup', 'click', 'keydown']) target.addEventListener?.(type, answer, {capture: true, passive: true});
}

// Let the browser run: whatever waits, or the frame that answers a touch.
export const pauseFrame = () => unanswered ? drawn() : yieldTurn();

// `await turn()` between steps: it goes on at once until the turn is used up.
export function turns(sliceMs = 8, {pause = pauseFrame, clock = () => performance.now()} = {}) {
  let started = clock();
  return () => {
    if (!unanswered && clock() - started < sliceMs) return undefined;
    return pause().then(() => { started = clock(); });
  };
}
