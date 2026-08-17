.data 
N:.asciiz "Enter the value of N: "
r:.asciiz "Enter the value of r: "
Ans:.asciiz "Combination is: "
.text 
li $v0,4
la $a0,N
syscall 
li $v0,5
syscall 
addi $s0,$v0,0

li $v0,4
la $a0,r
syscall 
move $a0,$a1
li $v0,5
syscall 

addi $s1,$v0,0

sub $s2,$s0,$s1

jal Factorial1
jal Factorial2
jal Factorial3
mul $a0,$s1,$s2
div $a1,$s0,$a0

li $v0,4
la $a0,Ans
syscall 
move $a0,$a1
li $v0,1
syscall 
jal Exit

Factorial1:
addi $t0,$s0,0
loop1:
add $t0,$t0,-1
mul $s0,$s0,$t0
bne $t0,1,loop1
jr $ra
b loop1

Factorial2:
addi $t1,$s1,0
loop2:
add $t1,$t1,-1
mul $s1,$s1,$t1
bne $t1,1,loop2
jr $ra
b loop2

Factorial3:
addi $t2,$s2,0
loop3:
add $t2,$t2,-1
mul $s2,$s2,$t2
bne $t2,1,loop3
jr $ra
b loop3

Exit:

