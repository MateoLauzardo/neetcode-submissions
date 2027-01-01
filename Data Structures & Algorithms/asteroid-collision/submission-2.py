class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:


        stack = []  # asteroids that are still alive

        for asteroid in asteroids:
            alive = True

            # only a left-moving asteroid can hit something in the stack
            if asteroid < 0:

                # keep crashing while the top is moving right
                while alive and stack and stack[-1] > 0:

                    top_size = abs(stack[-1])
                    my_size = abs(asteroid)

                    if top_size < my_size:
                        stack.pop()       # top explodes, I keep going

                    elif top_size == my_size:
                        stack.pop()       # both explode
                        alive = False

                    else:
                        alive = False     # I explode

            # I survived, so add me
            if alive:
                stack.append(asteroid)

        return stack

        