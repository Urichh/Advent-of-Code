pass_start = 1392
pass_len = 16
input = "bvkfpthd"
step = 1

while len(input) < pass_start - 1 + pass_len:
    input += input[step-1:step*2-1][::-1]
    step += 1

print(input[pass_start-1:pass_start-1+pass_len])