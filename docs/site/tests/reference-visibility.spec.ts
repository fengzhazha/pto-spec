import {expect, test} from '@playwright/test';

const registerReference = '/units/PTO-ARCH-DATA-TYPES-SYSTEM-REGISTERS/';
const registerAnchor = 'register-EBSTATEP_ACRn';

for (const locale of [
  {prefix: '', aliases: 'Assembler input aliases', registers: 'System register index'},
  {prefix: '/zh-CN', aliases: '汇编输入别名', registers: '系统寄存器索引'},
]) {
  test.describe(locale.prefix || 'English', () => {
    test.describe('static reference', () => {
      test.use({javaScriptEnabled: false});

      test('shows legacy barrier spellings beside canonical syntax', async ({page}) => {
        for (const [mnemonic, canonical, alias] of [
          ['DSB', 'dsb pred_imm, succ_imm', 'fence.d pred_imm, succ_imm'],
          ['ISB', 'isb', 'fence.i'],
        ]) {
          await page.goto(`${locale.prefix}/instructions/scalar/sys/${mnemonic}/`);
          const syntax = page.locator('#assembly-syntax-heading');
          await expect(syntax.getByRole('heading', {name: locale.aliases, exact: true})).toBeVisible();
          await expect(syntax.getByText(canonical, {exact: true})).toBeVisible();
          await expect(syntax.getByText(alias, {exact: true})).toBeVisible();
        }
      });

      test('lists the exception status pointer in the system-register index', async ({page}) => {
        await page.goto(`${locale.prefix}${registerReference}#${registerAnchor}`);
        const index = page.getByRole('region', {name: locale.registers});
        const row = index.getByRole('row', {name: /EBSTATEP_ACRn/});
        await expect(row).toBeVisible();
        await expect(row.getByText('0xF04', {exact: true})).toBeVisible();
        await expect(row.getByText('RW', {exact: true})).toBeVisible();
        await expect(index.getByRole('link').first()).toHaveAttribute('href', /\/asl\/arch\/data-types\/system-registers\.asl/);
      });
    });

    test('finds the register in site search and links to the localized row', async ({page}) => {
      await page.goto(`${locale.prefix}/search/?q=EBSTATEP_ACRn`);
      const result = page.getByRole('link', {name: 'EBSTATEP_ACRn', exact: true});
      await expect(result).toHaveAttribute('href', `${locale.prefix}${registerReference}#${registerAnchor}`);
      await result.click();
      await expect(page.locator(`#${registerAnchor}`)).toBeVisible();
    });
  });
}
