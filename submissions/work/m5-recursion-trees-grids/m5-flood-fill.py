def flood_fill(image, sr, sc, color):
    old = image[sr][sc]

    if old == color:
        return image

    def fill(r, c):
        if r < 0 or r >= len(image) or c < 0 or c >= len(image[0]):
            return

        if image[r][c] != old:
            return

        image[r][c] = color

        fill(r + 1, c)
        fill(r - 1, c)
        fill(r, c + 1)
        fill(r, c - 1)

    fill(sr, sc)
    return image


# Example 1
image1 = [[1, 1, 1],
          [1, 1, 0],
          [1, 0, 1]]

print(flood_fill(image1, 1, 1, 2))

# Example 2
image2 = [[0, 0, 0],
          [0, 0, 0]]

print(flood_fill(image2, 0, 0, 0))