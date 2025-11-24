def hanoi(n, source, target, aux):
    if n == 1:
        print(f"move disk 1 from {source} -> {target}")
        return
    hanoi(n-1, source, aux, target)
    print(f"move disk {n} from {source} -> {target}")
    hanoi(n-1, aux, target, source)


n = int(input("Enter number of disks: "))
hanoi(n, "A", "C", "B")
