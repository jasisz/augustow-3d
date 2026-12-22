import test from 'node:test';
import assert from 'node:assert/strict';
import {requestScene, takeSceneRequest} from '../src/start-page.js';

const page = search => ({location: {search}, asked: [], fetch(url, options) { this.asked.push([url, options.cache]); return Promise.reject(new Error('offline')); }});

test('the page asks for its scene file once and hands the request to the viewer', async () => {
  const win = page('?time=12:00');
  requestScene(win, '/a/scene.json');
  assert.deepEqual(win.asked, [['/a/scene.json', 'no-cache']]);
  await assert.rejects(takeSceneRequest(win, '/a/scene.json'), /offline/);
  assert.equal(takeSceneRequest(win, '/a/scene.json'), null);
});

test('the drawing of another scene is asked for with it, but not for a shared link', () => {
  const pictures = {'/b/scene.json': '/b/picture.json'};
  for (const [search, asked] of [['', 1], ['?scene=/b/scene.json', 2], ['?scene=/b/scene.json&cam=1,2,3,4,5', 1], ['?scene=/b/scene.json&intro=0', 1]]) {
    const win = page(search);
    requestScene(win, '/a/scene.json', pictures);
    assert.equal(win.asked.length, asked, search);
  }
});

test('a scene named in the address is the one requested, and another file is not taken for it', () => {
  const win = page('?scene=/b/scene.json');
  requestScene(win, '/a/scene.json');
  assert.equal(win.asked[0][0], '/b/scene.json');
  assert.equal(takeSceneRequest(win, '/a/scene.json'), null);
});
