import assert from "node:assert/strict";
import { test } from "node:test";
import { PLAIN_LABEL, PLAIN_LOOK, readingText, sensorKey } from "../src/keys.ts";

const svgOf = (image) => decodeURIComponent(image.split(",").slice(1).join(","));
const textsOf = (image) => [...svgOf(image).matchAll(/<text[^>]*>([^<]*)<\/text>/g)]
  .map((match) => match[1]);
const sizeOf = (image, text) =>
  Number(new RegExp(`font-size="([\\d.]+)"[^>]*>${text}<`).exec(svgOf(image))[1]);
const line = (value, over = {}) =>
  ({ value, quantity: "temperature", mark: "none", markText: "", online: true, ...over });
const labelled = (over) => ({ ...PLAIN_LOOK, label: { ...PLAIN_LABEL, ...over } });

test("a reading takes the decimals, the unit and the comma of its reader", () => {
  assert.equal(readingText(252, 1, "°C", "pt"), "25,2°");
  assert.equal(readingText(252, 1, "°C", "en"), "25.2°");
  assert.equal(readingText(-35, 1, "°C", "es"), "-3,5°");
  assert.equal(readingText(59, 0, "%", "pt"), "59%");
  assert.equal(readingText(1381, 1, "V", "pt"), "138 V");
  assert.equal(readingText(2, 3, "kWh", "pt"), "0,002 kWh");
  assert.equal(readingText(12345, 0, "ppm", "en"), "12345 ppm");
});

test("a reading that has not arrived is a dash, never a zero", () => {
  assert.equal(readingText(undefined, 1, "°C", "pt"), "—");
  assert.equal(readingText("unknown", 0, "%", "pt"), "—");
});

test("each of the two readings carries its own icon or text", () => {
  const plain = sensorKey(line("25,2°"), line("59%"), "Bedroom", "", "lan");
  assert.deepEqual(textsOf(plain), ["25,2°", "59%", "Bedroom"]);

  const written = sensorKey(line("25,2°", { mark: "text", markText: "air" }),
    line("59%", { quantity: "humidity", mark: "text", markText: "hum." }), "Bedroom", "", "lan");
  assert.deepEqual(textsOf(written), ["air", "25,2°", "hum. 59%", "Bedroom"]);

  const drawn = sensorKey(line("25,2°", { mark: "icon" }),
    line("59%", { quantity: "humidity", mark: "icon" }), "Bedroom", "", "lan");
  assert.deepEqual(textsOf(drawn), ["25,2°", "59%", "Bedroom"]);
  assert.ok(svgOf(drawn).split("<path").length > svgOf(plain).split("<path").length + 1);
});

test("a long value shrinks instead of running off the key", () => {
  const short = sensorKey(line("9°"), null, "", "", "lan");
  const long = sensorKey(line("0,002 kWh", { mark: "icon" }), null, "", "", "lan");
  assert.ok(sizeOf(long, "0,002 kWh") < sizeOf(short, "9°"));
});

test("the number survives any label, which gives up lines before the number does", () => {
  const title = "Bedroom\nin the\ncorner\nupstairs";
  for (const size of [10, 20]) {
    for (const detail of ["", "offline"]) {
      const key = sensorKey(line("25,2°"), null, title, detail, "lan", labelled({ size }));
      const texts = textsOf(key);
      const shrunkTo = Number(/scale\(([\d.]+)\) translate\(-36/.exec(svgOf(key))?.[1] ?? 1);
      assert.ok(shrunkTo >= 0.6, `size ${size}: the number shrank to ${shrunkTo}`);
      assert.equal(texts[0], "25,2°");
      assert.ok(texts.length > (detail ? 2 : 1), `size ${size}: the label vanished`);
    }
  }
});

test("what the owner types is escaped", () => {
  const key = sensorKey(line("1°", { mark: "text", markText: "<b>&" }), null, "a<b", "", "lan");
  assert.ok(svgOf(key).includes("&lt;b&gt;&amp;") && svgOf(key).includes("a&lt;b"));
});
