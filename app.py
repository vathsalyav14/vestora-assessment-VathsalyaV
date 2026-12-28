from flask import Flask, render_template_string, request
from checker import evaluate_rows, load_register

app = Flask(__name__)
REGISTER = evaluate_rows(load_register("certificates.csv"))

HTML = """
<!doctype html>
<html>
<head><title>Certificate Checker</title></head>
<body style="font-family: sans-serif; max-width: 640px; margin: 40px auto;">
  <h2>Certificate Register Checker</h2>
  <form method="get">
    <label for="cert_no">Certificate Number:</label>
    <input id="cert_no" name="cert_no" value="{{ query }}" placeholder="e.g. C0001" required />
    <button type="submit">Check</button>
  </form>

  {% if query %}
    <hr />
    {% if not result %}
      <p><strong>Not found:</strong> No certificate with number "{{ query }}".</p>
    {% elif result.passed %}
      <p><strong>PASS:</strong> {{ query }} ({{ result.row.name }} — {{ result.row.course }}) passed both checks.</p>
    {% else %}
      <p><strong>FAIL:</strong> {{ query }} failed the following check(s):</p>
      <ul>
        {% if not result.code_ok %}
          <li><strong>Content hash check failed:</strong> stored code is <code>{{ result.row.code }}</code>, expected <code>{{ result.expected_code }}</code>.</li>
        {% endif %}
        {% if not result.prev_ok %}
          <li><strong>Previous code link failed:</strong> stored prev_code is <code>{{ result.row.prev_code }}</code>, expected <code>{{ result.expected_prev }}</code>.</li>
        {% endif %}
      </ul>
    {% endif %}
  {% endif %}
</body>
</html>
"""


@app.route("/")
def index():
    query = request.args.get("cert_no", "").strip().upper()
    result = REGISTER.get(query) if query else None
    return render_template_string(HTML, query=query, result=result)


if __name__ == "__main__":
    app.run(debug=True)
