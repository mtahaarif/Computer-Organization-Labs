.data 


input:.asciiz "Enter the base 10 value of operation: "
result:.asciiz "Your result is:"

.text 

li $v0,4
la $a0,input
syscall

li $v0,5
syscall 

move $t0,$v0
andi $t3,$t0,3221225472
srl $t3,$t3,30
andi $t2,$t0,1073709056
srl $t2,$t2,15
andi $t1,$t0,32767

beqz $t3,Add
beq $t3,1,Sub
beq $t3,2,Mul
beq $t3,3,Div

Add:
add $s1,$t1,$t2
li $v0,4
la $a0,result
syscall
li $v0,1
move $a0,$s1
syscall 
b Exit

Sub:
sub  $s1,$t1,$t2
li $v0,4
la $a0,result
syscall
li $v0,1
move $a0,$s1
syscall 
b Exit

Mul:
mul $s1,$t1,$t2
li $v0,4
la $a0,result
syscall

li $v0,1
move $a0,$s1
syscall 
b Exit

Div:
div $s1,$t1,$t2
li $v0,4
la $a0,result
syscall
li $v0,1
move $a0,$s1
syscall 
b Exit

Exit:




