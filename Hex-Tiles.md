> The **`hex_tiles`** [brush](Brush-Shaders) generates a hexagonal grid, with each hexgon color chosen at random from the selected colors in the palette.

<!-- TOC -->
- [Parameters](#parameters)
- [Scale](#scale)
- [Outline](#outline)
- [Download](#download)
<!-- END -->

## Parameters

Parameter | Description
--------- | -----------
**Scale** | Size of the hexagons
**Outline** | When greater than zero, adjusts the spacing between each hexgon. When less than zero, the hexagons are outlined.
**Seed**   | Global seed

## Scale

<!-- SAMPLE hex_tiles scale 3 -->
<table>
	<tr>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.13.1/hex_tiles_scale_5.jpg" alt="Example of a 'Scale' value of 5"></td>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.13.1/hex_tiles_scale_10.jpg" alt="Example of a 'Scale' value of 10"></td>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.13.1/hex_tiles_scale_20.jpg" alt="Example of a 'Scale' value of 20"></td>
	</tr>
	<tr>
		<th>Scale: <code>5</code></th>
		<th>Scale: <code>10</code></th>
		<th>Scale: <code>20</code></th>
	</tr>
</table>
<!-- END -->

## Outline

<!-- SAMPLE hex_tiles outline 3 -->
<table>
	<tr>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.13.1/hex_tiles_outline_m20.png" alt="Example of a 'Outline' value of -20"></td>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.13.1/hex_tiles_outline_0.png" alt="Example of a 'Outline' value of 0"></td>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.13.1/hex_tiles_outline_20.png" alt="Example of a 'Outline' value of 20"></td>
	</tr>
	<tr>
		<th>Outline: <code>-20</code></th>
		<th>Outline: <code>0</code></th>
		<th>Outline: <code>20</code></th>
	</tr>
</table>
<!-- END -->

<!-- DW hex_tiles -->
## Download
View the shaders below or [download the latest release](https://github.com/lachlanmcdonald/magicavoxel-shaders/releases):
- [hex_tiles](https://raw.githubusercontent.com/lachlanmcdonald/magicavoxel-shaders/master/shader/hex_tiles.txt)
<!-- END -->
