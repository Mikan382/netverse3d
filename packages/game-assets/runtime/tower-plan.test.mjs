import assert from 'node:assert/strict';
import { test } from 'node:test';
import { readFileSync } from 'node:fs';
import { TOWER_EXAMPLES, towerPlan } from './tower-plan.mjs';

test('ba toà dùng cùng bộ module, tháp cao 20 tầng trên đế 3 tầng', () => {
  assert.equal(TOWER_EXAMPLES.length, 3);
  const plan = towerPlan(TOWER_EXAMPLES[0]);
  assert.equal(Math.max(...plan.map(([, position]) => position[1])), 92);
  assert.ok(plan.some(([part]) => part.startsWith('tower_lobby_')));
  assert.ok(plan.some(([part]) => part.startsWith('tower_corner_')));
  assert.ok(plan.some(([part]) => part.startsWith('tower_louver_')));
  assert.deepEqual(plan, towerPlan(TOWER_EXAMPLES[0]));
});

test('mọi ô nằm trên lưới 4 m, không đặt trùng module cùng cao độ', () => {
  for (const example of TOWER_EXAMPLES) {
    const plan = towerPlan(example);
    const locations = plan.map(([, position]) => position.join(','));
    assert.equal(new Set(locations).size, locations.length);
    for (const [, position, rotation] of plan) {
      assert.ok(position.every((value) => Number.isInteger(value / 4)));
      assert.ok(Number.isInteger(rotation / (Math.PI / 2)));
    }
  }
});

test('tỉ lệ cửa sáng có hai biên tắt hết và sáng hết', () => {
  const recipe = TOWER_EXAMPLES[0];
  for (const [litRatio, variant] of [
    [0, 'a'],
    [1, 'b'],
  ]) {
    const walls = towerPlan({ ...recipe, litRatio }).filter(([part]) =>
      /^tower_(glass|louver|technical)_/.test(part),
    );
    assert.ok(walls.length > 0);
    assert.ok(walls.every(([part]) => part.endsWith(`_${variant}`)));
  }
});

test('từ chối tầng phân số, tháp vượt đế, tháp chồng nhau và dữ liệu không hữu hạn', () => {
  const recipe = TOWER_EXAMPLES[0];
  assert.throws(() => towerPlan({ ...recipe, podium: { ...recipe.podium, floors: 1.5 } }));
  assert.throws(() => towerPlan({ ...recipe, towers: [{ ...recipe.towers[0], x: 99 }] }));
  assert.throws(() => towerPlan({ ...recipe, towers: [recipe.towers[0], recipe.towers[0]] }));
  assert.throws(() => towerPlan({ ...recipe, origin: [Infinity, 0, 0] }));
  assert.throws(() => towerPlan({ ...recipe, litRatio: NaN }));
  assert.throws(() => towerPlan({ ...recipe, towers: [] }));
});

test('dịch gốc chỉ đổi vị trí, không đổi module hay thứ tự', () => {
  const recipe = TOWER_EXAMPLES[0];
  const initial = towerPlan(recipe);
  const moved = towerPlan({ ...recipe, origin: [8, 4, -12] });
  assert.deepEqual(
    moved,
    initial.map(([part, [x, y, z], rotation]) => [part, [x + 8, y + 4, z - 12], rotation]),
  );
});

test('bốn góc quay ra ngoài và mái có lan can ở mép', () => {
  const plan = towerPlan(TOWER_EXAMPLES[0]);
  const corners = plan.filter(([part, [, y]]) => part === 'tower_podium_corner_a' && y === 0);
  assert.deepEqual(
    corners.map(([, , rotation]) => rotation),
    [0, (-3 * Math.PI) / 2, -Math.PI / 2, -Math.PI],
  );
  assert.ok(plan.some(([part]) => part === 'tower_terrace_b'));
  assert.ok(plan.some(([part]) => part === 'tower_terrace_c'));
  assert.ok(towerPlan(TOWER_EXAMPLES[2]).some(([part]) => part === 'tower_corner_b'));
});

test('mọi module trong ba toà có biến thể và bản LOD được đăng ký', () => {
  const config = JSON.parse(readFileSync(new URL('../assets.config.json', import.meta.url)));
  const kit = config.kits.find(({ file }) => file === 'tower-parts.glb');
  const names = new Set(
    Object.entries(kit.slots).flatMap(([slot, spec]) =>
      spec.variants.map((variant) => `${slot}_${variant}`),
    ),
  );
  for (const recipe of TOWER_EXAMPLES) {
    for (const [part] of towerPlan(recipe)) assert.ok(names.has(part), part);
  }
  for (const spec of Object.values(kit.slots)) {
    assert.equal(spec.lod.suffix, 'low');
    assert.ok(spec.lod.maxTriangles < spec.maxTriangles);
    assert.equal(spec.lod.distance, 48);
  }
});
