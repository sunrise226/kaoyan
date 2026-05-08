from playwright.sync_api import sync_playwright
import os

SCREENSHOT_DIR = 'd:/kaoyan/test-screenshots'
os.makedirs(SCREENSHOT_DIR, exist_ok=True)

def screenshot(page, name):
    path = f'{SCREENSHOT_DIR}/{name}.png'
    page.screenshot(path=path, full_page=True)
    print(f'  Screenshot: {path}')

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1440, "height": 900})

    # Step 1: Login page
    print('1. Login Page')
    page.goto('http://localhost:5173/login')
    page.wait_for_load_state('networkidle')
    page.wait_for_timeout(1000)
    screenshot(page, '01-login-page')
    assert page.locator('input[placeholder="请输入用户名"]').is_visible(), 'Username input not visible'
    assert page.locator('input[placeholder="请输入密码"]').is_visible(), 'Password input not visible'
    print('  Form fields OK')

    # Step 2: Login
    print('2. Login')
    page.fill('input[placeholder="请输入用户名"]', 'testuser')
    page.fill('input[placeholder="请输入密码"]', '123456')
    page.click('button:has-text("登录")')
    page.wait_for_url('**/dashboard**', timeout=10000)
    page.wait_for_load_state('networkidle')
    page.wait_for_timeout(2000)
    screenshot(page, '02-dashboard')
    print('  Login successful, redirected to dashboard')

    # Step 3: Dashboard
    print('3. Dashboard')
    # Countdown cards
    cards = page.locator('.top-cards .el-card').all()
    print(f'  Countdown cards: {len(cards)}')
    assert len(cards) >= 2, 'Missing countdown cards'
    # Charts
    assert page.locator('canvas').count() >= 1, 'No ECharts rendered'
    print('  ECharts canvas found')
    # Timeline
    timeline_items = page.locator('.el-timeline-item').all()
    print(f'  Timeline items: {len(timeline_items)}')
    assert len(timeline_items) > 0, 'No timeline items'
    screenshot(page, '03-dashboard-full')

    # Step 4: Subjects page
    print('4. Subjects')
    page.click('text=科目管理')
    page.wait_for_load_state('networkidle')
    page.wait_for_timeout(1000)
    rows = page.locator('.el-table__body tr').all()
    print(f'  Subject rows: {len(rows)}')
    assert len(rows) >= 4, f'Expected 4+ subjects, got {len(rows)}'
    screenshot(page, '04-subjects')

    # Step 5: Plans page
    print('5. Plans')
    page.click('text=计划管理')
    page.wait_for_load_state('networkidle')
    page.wait_for_timeout(1000)
    rows = page.locator('.el-table__body tr').all()
    print(f'  Plan rows: {len(rows)}')
    assert len(rows) >= 3, f'Expected 3+ plans, got {len(rows)}'
    # Test phase filter
    page.click('.el-select:has-text("选择阶段")')
    page.wait_for_timeout(500)
    page.click('.el-select-dropdown__item:has-text("基础阶段")')
    page.wait_for_timeout(800)
    filtered_rows = page.locator('.el-table__body tr').all()
    print(f'  Plans after phase filter: {len(filtered_rows)}')
    screenshot(page, '05-plans-filtered')

    # Step 6: Check-in page
    print('6. Check-in')
    page.click('text=每日打卡')
    page.wait_for_load_state('networkidle')
    page.wait_for_timeout(1000)
    rows = page.locator('.el-table__body tr').all()
    print(f'  Check-in rows: {len(rows)}')
    assert len(rows) >= 1, f'Expected 1+ checkins, got {len(rows)}'
    screenshot(page, '06-checkin')

    # Step 7: Profile page
    print('7. Profile')
    page.click('text=个人信息')
    page.wait_for_load_state('networkidle')
    page.wait_for_timeout(1000)
    assert page.locator('input[disabled]').count() >= 2, 'Disabled username/email fields missing'
    screenshot(page, '07-profile')

    # Step 8: Logout
    print('8. Logout')
    page.click('button:has-text("退出登录")')
    page.wait_for_url('**/login**', timeout=10000)
    page.wait_for_load_state('networkidle')
    page.wait_for_timeout(500)
    assert 'login' in page.url, 'Not redirected to login'
    screenshot(page, '08-logout')
    print('  Logout successful')

    browser.close()
    print('\n=== ALL TESTS PASSED ===')
