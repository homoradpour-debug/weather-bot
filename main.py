name: Send Daily Calendar

on:
  schedule:
    # ساعت ۳:۳۰ بامداد به وقت جهانی (UTC) = ۷:۰۰ صبح به وقت ایران
    - cron: '30 3 * * *'
  workflow_dispatch: # برای تست دستی با زدن یک دکمه

jobs:
  run-calendar:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout Code
        uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.10'

      - name: Install Dependencies
        run: |
          pip install requests jdatetime

      - name: Run Calendar Script
        run: python main.py
