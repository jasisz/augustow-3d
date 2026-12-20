// SPDX-License-Identifier: GPL-3.0-or-later
// Where a photograph taken from a known place stands in the view (photo-spots.js). Angles in radians, `fov` in degrees.

// The vertical angle of view that fits the whole picture: a screen narrower than the print needs a wider one.
export function fittingFov(fov, aspect, screen) {
  if (!(aspect > screen)) return fov;
  return Math.min(110, 2 * Math.atan(Math.tan(fov * Math.PI / 360) * aspect / screen) * 180 / Math.PI);
}

// The camera that shows the whole print inside `room` ({left, top, width, height}) of a screen `width` by `height`, in pixels:
// a wider lens for a smaller room, turned a little so that the print stands in the middle of the room.
export function fittingPose({heading, tilt, fov}, aspect, {width, height}, room) {
  const half = Math.tan(fov * Math.PI / 360), wanted = Math.min(room.height / (2 * half), aspect ? room.width / (2 * half * aspect) : Infinity);
  const lens = Math.min(110, 2 * Math.atan(height / 2 / wanted) * 180 / Math.PI), scale = height / 2 / Math.tan(lens * Math.PI / 360);
  const right = room.left + room.width / 2 - width / 2, down = room.top + room.height / 2 - height / 2;
  return {heading: heading - Math.atan(right / scale), tilt: tilt + Math.atan(down / scale), fov: lens};
}

// Points on the four corners of the print, clockwise from its upper left, as offsets from the eye.
export function printCorners({heading, tilt, fov, roll = 0}, aspect, far = 100) {
  const [sh, ch, st, ct, sr, cr] = [heading, tilt, roll].flatMap(a => [Math.sin(a), Math.cos(a)]), half = Math.tan(fov * Math.PI / 360);
  const ahead = [sh * ct, st, -ch * ct], side = [ch, 0, sh], over = [-sh * st, ct, ch * st];
  return [[-1, 1], [1, 1], [1, -1], [-1, -1]].map(([u, v]) => ahead.map((a, i) =>
    far * (a + half * (aspect * u * (side[i] * cr - over[i] * sr) + v * (over[i] * cr + side[i] * sr)))));
}

// The CSS transform that lays a `width` by `height` box, its origin in the upper left, on four points given clockwise.
export function quadTransform(width, height, [p, q, r, s]) {
  const ax = q.x - r.x, ay = q.y - r.y, bx = s.x - r.x, by = s.y - r.y, cx = p.x - q.x + r.x - s.x, cy = p.y - q.y + r.y - s.y;
  const det = ax * by - bx * ay, g = (cx * by - bx * cy) / det, h = (ax * cy - cx * ay) / det;
  const n = value => +value.toFixed(9);
  return `matrix3d(${[(q.x - p.x + g * q.x) / width, (q.y - p.y + g * q.y) / width, 0, g / width, (s.x - p.x + h * s.x) / height,
    (s.y - p.y + h * s.y) / height, 0, h / height, 0, 0, 1, 0, p.x, p.y, 0, 1].map(n).join(',')})`;
}
