# DevOps Starter Repo

A tiny project to see CI in action. `calculator.py` adds two numbers. `test_calculator.py` checks it. Every time you push, GitHub Actions runs the tests automatically.

## Do this
1. Click **Use this template**, then **Create a new repository** (or **Fork**). Make it Public.
2. Clone your copy in VS Code: `git clone https://github.com/<your-username>/<repo-name>.git`
3. Open the **Actions** tab on GitHub. You should see a green tick.

## Break it on purpose
Change `return a + b` to `return a - b` in `calculator.py`, then:
```
git add .
git commit -m "break the add function"
git push
```
Open **Actions**: red X. The robot caught the bug. Change it back, push again: green.

## Add your own test
Add this inside the `TestAdd` class in `test_calculator.py`, then push:
```python
    def test_ten_plus_five(self):
        self.assertEqual(add(10, 5), 15)
```

No VS Code? Press `.` (full stop) on your repo page. It opens an editor in the browser.
