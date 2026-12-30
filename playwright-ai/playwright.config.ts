import { defineConfig,devices } from "@playwright/test";
export default defineConfig({
  testDir: './tests',
  fullyParallel: true,
  retries: 0,
  reporter:'html',
  use:{
   baseURL:'http://localhost:8000',
   trace: 'on-first-retry',
        screenshot: 'only-on-failure',
        ...devices['Desktop Chrome'],



  },
  webServer: {
    command: 'python3 -m http.server 8000 --directory demo-app',
    url: 'http://localhost:8000/login.html',
    reuseExistingServer: !process.env.CI,
    timeout: 10000,
},







});