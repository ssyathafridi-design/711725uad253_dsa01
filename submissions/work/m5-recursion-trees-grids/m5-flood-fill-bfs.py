
from collections import deque

def flood_fill_bfs(image, sr, sc, color):
    old = image[sr][sc]

    if old == color:
        return image

    queue = deque()

    # Paint the start cell and add it to queue
    image[sr][sc] = color
    queue.append((sr, sc))

    while queue:
        r, c = queue.popleft()

        # Four directions: Down, Up, Right, Left
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        for dr, dc in directions:
            nr = r + dr
            nc = c + dc

            # Check boundary
            if (0 <= nr < len(image) and
                0 <= nc < len(image[0]) and
                image[nr][nc] == old):

                image[nr][nc] = color
                queue.append((nr, nc))

    return image


image = [[1, 1, 1],
         [1, 1, 0],
         [1, 0, 1]]

print(flood_fill_bfs(image, 1, 1, 2))
