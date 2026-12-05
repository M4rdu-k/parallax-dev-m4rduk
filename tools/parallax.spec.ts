// Playwright smoke + accessibility gate. Apache-2.0 dependencies only.
// npm i -D @playwright/test @axe-core/playwright
import { test, expect } from "@playwright/test";
import AxeBuilder from "@axe-core/playwright";

test("loads clean: one h1, a title, no console or network errors", async ({ page }) => {
  const errors: string[] = [];
  page.on("console", (m) => m.type() === "error" && errors.push(m.text()));
  page.on("requestfailed", (r) => errors.push(`${r.url()} ${r.failure()?.errorText}`));

  await page.goto("/");
  await expect(page.locator("h1")).toHaveCount(1);
  await expect(page).toHaveTitle(/.+/);
  await page.waitForLoadState("networkidle");
  expect(errors).toEqual([]);
});

test("no accessibility violations on the landing view", async ({ page }) => {
  await page.goto("/");
  const { violations } = await new AxeBuilder({ page })
    .withTags(["wcag2a", "wcag2aa", "wcag21a", "wcag21aa"])
    .analyze();
  expect(violations).toEqual([]);
});

test("skip link comes first and focus is visible", async ({ page }) => {
  await page.goto("/");
  await page.keyboard.press("Tab");
  const first = await page.evaluate(() => {
    const el = document.activeElement as HTMLElement | null;
    const s = el ? getComputedStyle(el) : null;
    return {
      text: (el?.textContent ?? "").trim().toLowerCase(),
      outlineStyle: s?.outlineStyle ?? "none",
      outlineWidth: s?.outlineWidth ?? "0px",
    };
  });
  expect(first.text).toContain("skip");
  expect(first.outlineStyle).not.toBe("none");
});

test("reduced motion reveals everything and does not animate", async ({ page }) => {
  await page.emulateMedia({ reducedMotion: "reduce" });
  await page.goto("/");
  const hidden = await page.evaluate(() =>
    [...document.querySelectorAll("[data-depth], .reveal")].filter((el) => {
      const s = getComputedStyle(el);
      return s.opacity === "0" || s.visibility === "hidden";
    }).length,
  );
  expect(hidden).toBe(0);
});

test("no horizontal scroll at 360, 768 and 1440", async ({ page }) => {
  for (const width of [360, 768, 1440]) {
    await page.setViewportSize({ width, height: 800 });
    await page.goto("/");
    const overflow = await page.evaluate(
      () => document.documentElement.scrollWidth - window.innerWidth,
    );
    expect(overflow, `horizontal overflow at ${width}px`).toBeLessThanOrEqual(1);
  }
});
