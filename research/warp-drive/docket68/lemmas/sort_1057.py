#!/usr/bin/env python3
"""sort_1057.py -- the 92 sound laws of LAWS-962.tsv and the 61 rows of ROWS-998.tsv that stand, sorted by hand (one hand,
unchecked) into kinds of cannot.  Writes nothing; cannots_1057.py reads KIND.  Rule, laid down before the count:
 a sentence is a CANNOT if its weight lies in something that is shut out (never, none, nought, no more, no less, only one).
   S sign    shut out because it would turn its sign, or change, under a mirror, a turn or a shift that keeps the rest
   R reach   shut out because nothing can get from there to here (light's cone, an edge, a side not touched)
   N nought  shut out because something would lie below nought (energy, push, norm), or a fall to rest that follows from it
   C count   shut out because a total, a charge or a count is kept, or comes in whole steps
   Q quanta  shut out by quantum rules (one pair, one share; both at once; no one-way; no mixing of terms)
   U only    shut out because a law leaves one answer, or no break, or no such thing
 else A: an amount, a likeness, a count or a thing that exists.
z after the letter: a size (a length, or an energy with h and c) stands in the sentence or in its ground.
"""
LAWS = {
"L216":"N","L217":"A","L218":"C","L219":"U","L220":"R","L221":"A","L222":"A","L223":"Az","L224":"A","L225":"A","L226":"A","L227":"A","L228":"A",
"L229":"A","L230":"A","L231":"N","L232":"A","L233":"A","L234":"A","L235":"A","L236":"A","L237":"N","L238":"N","L239":"C","L240":"A","L241":"N",
"L242":"C","L243":"A","L244":"A","L245":"C","L246":"N","L247":"S","L248":"U","L249":"Q","L250":"Q","L251":"Q","L252":"A","L253":"C","L254":"Q",
"L255":"U","L256":"S","L257":"S","L258":"S","L259":"U","L260":"A","L261":"A","L262":"A","L263":"A","L264":"A","L265":"A","L266":"S","L267":"A",
"L268":"A","L269":"A","L270":"A","L271":"A","L272":"Nz","L273":"Q","L274":"S","L275":"A","L276":"A","L277":"A","L278":"Q","L279":"A","L280":"A",
"L281":"A","L282":"Az","L283":"S","L284":"A","L285":"A","L286":"Q","L287":"Uz","L288":"N","L289":"A","L290":"N","L291":"Qz","L292":"Q","L293":"A",
"L294":"Q","L295":"Q","L296":"U","L297":"S","L298":"Q","L299":"Q","L300":"Q","L301":"S","L302":"A","L303":"A","L304":"A","L305":"C","L306":"A",
"L307":"N"}
ROWS = {
"G2":"Az","H2tu":"A","O1bs":"U","O1cs":"U","O1b":"U","O1c":"U","O2":"A","O3":"N","O3gs":"N","O3g":"N","Z1q":"N","Z1ts":"N","Z1t":"N","Z2rs":"N",
"Z2r":"N","Z3a":"Nz","Z3bs":"N","Z3b":"N","Z3q":"N","Z3c":"N","Z3d":"N","B2":"U","B2ts":"S","B2t":"A","B4a":"R","B4ds":"A","B4d":"A","B5a":"N",
"B5cs":"N","B5c":"N","B5pu":"N","B5px":"N","B5b":"N","B6":"A","B8":"U","B9":"A","B10":"A","I2":"A","E2us":"C","E2u":"C","E2xs":"C","E2x":"C",
"E3":"Cz","E4rs":"C","E4r":"C","R3":"Az","ENCODE":"A","M1s":"S","M1":"A","M1P2xs":"A","M1P2x":"A","FARs":"R","FAR":"R","G0s":"U","GMID":"A",
"SETTLEs":"U","SETTLE":"N","SETTLEa":"N","SOURCE":"Qz","QB":"C","MB":"C"}
# signs of the hidden ways' own mirrors (the g's alphabet): which of the S ones are of that kind
G_KIND = {"L257","L258","L266","B2ts","M1s"}
