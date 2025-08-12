#!/usr/bin/env python3

class SignalUntangler:
    """
    Signal untangling using DP
    """
    
    def __init__(self):
        # need these to count operations for complexity analysis
        self.comparison_count = 0      
        self.dp_operations = 0          
    
    def reset_counters(self):
        # reset before each test
        self.comparison_count = 0
        self.dp_operations = 0
    
    def is_interweaving(self, s, x, y):
        """
        Check if s is an interweaving of x and y repetitions.
        Trying different starting positions to handle noise at the beginning.
        
        Returns: (result, comparisons, dp_ops)
        """
        self.reset_counters()
        
        # can't interweave empty patterns
        if not x or not y:
            return False, self.comparison_count, self.dp_operations
        
        n = len(s)
        m = len(x)
        p = len(y)
        
        # need at least one complete x and y
        if n < m + p:
            return False, self.comparison_count, self.dp_operations
        
        # try each starting position - handles noise/extra chars at beginning
        for start in range(n):
            if self._check_from_position(s, x, y, start):
                # found one!
                return True, self.comparison_count, self.dp_operations
        
        # no luck
        return False, self.comparison_count, self.dp_operations
    
    def _check_from_position(self, s, x, y, start):
        """
        DP to check from a specific start position.
        
        State: (i, j, k, fx, fy)
        - i: where we are in s (from start)
        - j: where we are in pattern x (wraps around)
        - k: where we are in pattern y (wraps around)  
        - fx: did we finish at least one x?
        - fy: did we finish at least one y?
        """
        n = len(s)
        m = len(x)
        p = len(y)
        length = n - start  
        
        # using dict instead of huge 5D array - saves memory
        # most states aren't reachable anyway
        dp = {}
        
        # start: nothing matched yet
        dp[(0, 0, 0, False, False)] = True
        self.dp_operations += 1
        
        # go through each position
        for i in range(length):
            new_states = {}
            
            # check current states
            for (pos, j, k, fx, fy), valid in dp.items():
                if pos != i or not valid:
                    continue
                
                c = s[start + i]
                
                # try assigning to x
                self.comparison_count += 1  
                if j < m and c == x[j]:
                    # matches x! 
                    next_j = (j + 1) % m  # wrap around
                    next_fx = fx or (j == m - 1)  # just finished an x?
                    new_states[(i + 1, next_j, k, next_fx, fy)] = True
                    self.dp_operations += 1
                
                # try assigning to y
                self.comparison_count += 1  
                if k < p and c == y[k]:
                    # matches y!
                    next_k = (k + 1) % p  # wrap around
                    next_fy = fy or (k == p - 1)  # just finished a y?
                    new_states[(i + 1, j, next_k, fx, next_fy)] = True
                    self.dp_operations += 1
            
            dp.update(new_states)
        
        # check for valid solution - need both patterns complete
        # and at least m+p chars processed
        for (pos, j, k, fx, fy), valid in dp.items():
            if valid and fx and fy and pos >= m + p:
                return True
        
        return False