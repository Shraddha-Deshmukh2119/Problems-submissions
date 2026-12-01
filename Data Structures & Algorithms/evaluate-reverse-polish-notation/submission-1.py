class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        self.st=[]

        for t in tokens:
            if t =='+':
                first=self.st.pop()
                second=self.st.pop()
                self.st.append(int(second)+int(first))
            elif t =='-':
                first=self.st.pop()
                second=self.st.pop()
                self.st.append(int(second)-int(first))
            elif t =='*':
                first=self.st.pop()
                second=self.st.pop()
                self.st.append(int(second)*int(first))
            elif t =='/':
                first=self.st.pop()
                second=self.st.pop()
                self.st.append(int(second)/int(first))
            else:
                self.st.append(int(t))
        return int(self.st[-1])