def simplifyPath(path: str) -> str:
        stack = []
        components = path.split("/")
        print(f"components: {components}")

        for cp in components:
            if cp == '' or cp == '.':
                continue
            elif cp == '..':
                if stack:
                    
                    stack.pop()
                    print(f"pop:{stack}")
            else:
                stack.append(cp)
                print(f"stack: {stack}")
        return '/' + '/'.join(stack)

string = "../docs"
print(simplifyPath(string))