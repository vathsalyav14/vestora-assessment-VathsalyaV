1. Certificates with a mismatched content code:
There are 3 certificates whose stored code does not match the SHA-256 hash of their row contents: C0048, C0097, and C0132. In all three rows, the student name was changed to Arun Mehta after the original code was generated.
2. Certificates with a mismatched previous code:
There are 2 certificates whose prev_code does not match the code of the row right above them: C0073 (which does not match C0072) and C0120 (which does not match C0119).
3. Student and course pairs with more than one certificate:
There are 35 student and course pairs that appear more than once in the register. I grouped by student_no rather than name because different students share the same name in the dataset.
