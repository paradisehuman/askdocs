# Records docs/demo.gif:  vhs docs/demo.tape
# Run a search once first, so the recording does not include the model download.
Output docs/demo.gif
Set Shell bash
Set FontSize 17
Set Width 1120
Set Height 620
Set Padding 20
Set Theme "Catppuccin Mocha"
Set TypingSpeed 35ms
Hide
Type "source .venv/bin/activate && PS1='$ ' && clear"
Enter
Show
Type 'askdocs search evals/corpus "How do I stop brew updating itself on every install?" -k 3'
Sleep 400ms
Enter
Sleep 7s
Type "clear"
Enter
Type "askdocs eval evals/corpus evals/questions.jsonl --rerank"
Sleep 400ms
Enter
Sleep 20s
