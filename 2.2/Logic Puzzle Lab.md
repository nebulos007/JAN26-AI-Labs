## Logic Puzzle: Fox, Goose, & Grain

The Illusion of Reasoning: LLMs as Pattern Matchers
A fundamental concept that every AI-assisted developer must understand is that not all LLMs are true reasoning engines. Most do not "understand" logic, physics, or causality in the human sense. At their core, they are highly sophisticated probabilistic models trained to predict the next most likely sequence of tokens (words or code) based on the patterns they have learned from vast datasets of text and code. This is why they excel at tasks for which numerous examples exist in their training data, such as writing a web server or translating between programming languages. Conversely, they often fail at novel problems that require strict, step-by-step logical deduction and state management, as these tasks cannot be solved by pattern matching alone.

To demonstrate this , you will use various models in GitHub Copilot to solve the classic river crossing puzzle:

A farmer needs to transport a fox, a goose, and a bag of grain across a river using a boat that can only hold the farmer and one other item. The fox cannot be left alone with the goose, and the goose cannot be left alone with the grain. The objective is to find a sequence of moves that successfully transports all three items to the other side.

## Activity:
Ensure the VS Code Copilot Agent is set to Ask mode.
You will run this simulation two or three times with difference models and compare results. Decide which models you want to test.
Select your first Model. Give it the above text and (if needed) prompt it to write a program to solve this puzzle in the language of your choice. 
Read through the proposed code. What works? What is lacking? What could be better? 
Try again with another Model and review in the same manner.


## GPT-4.1
Here is a step-by-step solution to the classic "fox, goose, and grain" river crossing puzzle:

The farmer takes the goose across the river.
(Left: Farmer, Fox, Grain | Right: Goose)

The farmer returns alone.
(Left: Farmer, Fox, Grain | Right: Goose)

The farmer takes the fox across the river.
(Left: Grain | Right: Farmer, Fox, Goose)

The farmer brings the goose back.
(Left: Farmer, Goose, Grain | Right: Fox)

The farmer takes the grain across the river.
(Left: Goose | Right: Farmer, Fox, Grain)

The farmer returns alone.
(Left: Farmer, Goose | Right: Fox, Grain)

The farmer takes the goose across the river.
(Left: (empty) | Right: Farmer, Fox, Goose, Grain)

All three items and the farmer are now safely on the other side, with no item ever left in danger.

## GPT-5 mini 

Plan: Move the goose first, shuttle the fox and grain so forbidden pairs are never left alone.

Steps:

Farmer takes the goose across. (Left: fox, grain) (Right: goose)
Farmer returns alone. (Left: fox, grain) (Right: goose)
Farmer takes the fox across. (Left: grain) (Right: goose, fox)
Farmer brings the goose back. (Left: goose, grain) (Right: fox)
Farmer takes the grain across. (Left: goose) (Right: fox, grain)
Farmer returns alone. (Left: goose) (Right: fox, grain)
Farmer takes the goose across. (Left: — ) (Right: fox, goose, grain)
All items are now safely transported.

## Claude Haiku 4.5

I'll solve this classic river crossing puzzle for you.

Solution:

Move 1: Farmer takes the goose across the river

Left side: fox, grain | Right side: goose
Move 2: Farmer returns alone

Left side: fox, grain | Right side: goose
Move 3: Farmer takes the fox across the river

Left side: grain | Right side: fox, goose
Move 4: Farmer brings the goose back (this is key!)

Left side: grain, goose | Right side: fox
Move 5: Farmer takes the grain across the river

Left side: goose | Right side: fox, grain
Move 6: Farmer returns alone

Left side: goose | Right side: fox, grain
Move 7: Farmer takes the goose across the river

Left side: empty | Right side: fox, goose, grain ✓
Key insight: The critical move is step 4, where the farmer brings the goose back to prevent it from being left alone with either the fox or grain. This allows the farmer to safely transport the other items one at a time.


