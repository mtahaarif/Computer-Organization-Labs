.data 
input:.asciiz "Enter the number: "
even:.asciiz "Your Number is even. "
odd:.asciiz "Your Number is odd. "
.text 
li $v0,4
la $a0,input
syscall
li $v0,5
syscall
move $t0,$v0
andi $s0,$t0,1
beqz $s0,Even
li $v0,4
la $a0, odd
syscall
b exit
Even:
li $v0,4
la $a0, even
syscall
exit: