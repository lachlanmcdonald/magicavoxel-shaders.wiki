> The **`tiles_hex`** [brush](Brush-Shaders) generates a a hexagonl tile pattern of varying colors and heights from the selected colors in the palette.

<!-- TOC -->
  - [Parameters](#parameters)
- [Scale](#scale)
- [Outline](#outline)
  - [Download](#download)
<!-- END -->

## Parameters

Parameter | Description
--------- | -----------
**Scale** | Scale of each tile
**Outline** | Negative numbers produce hex tile outlines, an positive numbers produce spacing between the tiles.
**Seed** | Global seed.

# Scale

<!-- SAMPLE tiles_hex scale 2 -->
<table>
	<tr>
		<td width="50%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/tiles_hex_scale_10.png" alt="Example of a 'Scale' value of 10"></td>
		<td width="50%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/tiles_hex_scale_20.png" alt="Example of a 'Scale' value of 20"></td>
	</tr>
	<tr>
		<th>Scale: <code>10</code></th>
		<th>Scale: <code>20</code></th>
	</tr>
</table>
<!-- END -->

# Outline

<!-- SAMPLE tiles_hex outline 3 -->
<table>
	<tr>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/tiles_hex_outline_m20.png" alt="Example of a 'Outline' value of -20"></td>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/tiles_hex_outline_0.png" alt="Example of a 'Outline' value of 0"></td>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/tiles_hex_outline_20.png" alt="Example of a 'Outline' value of 20"></td>
	</tr>
	<tr>
		<th>Outline: <code>-20</code></th>
		<th>Outline: <code>0</code></th>
		<th>Outline: <code>20</code></th>
	</tr>
</table>
<!-- END -->

<!-- DW tiles -->
## Download
View the shaders below or [download the latest release](https://github.com/lachlanmcdonald/magicavoxel-shaders/releases):
- [brush/tiles](https://raw.githubusercontent.com/lachlanmcdonald/magicavoxel-shaders/master/shader/brush/tiles.txt)
<!-- END -->
