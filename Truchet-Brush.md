> The **truchet [brush](Brush-Shaders)** generates a [truchet tile pattern](https://en.wikipedia.org/wiki/Truchet_tiles) using the selected colors.

<!-- TOC -->
- [Parameters](#parameters)
  - [Modes](#modes)
  - [Jitter](#jitter)
  - [Line Width](#line-width)
- [Download](#download)
<!-- END -->

## Parameters

Parameter | Description
--------- | -----------
**Mode** | Color mode (see below)
**Size** | Size of the tiles (tilse are always square)
**Line Color** | Color of the grout line 
**Line Width** | Thickness of the grout line
**Jitter** | Additional jittering on each tile
**Seed** | Global seed 

### Modes

<!-- SAMPLE truchet mode 2 -->
<table>
	<tr>
		<td width="50%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/truchet_mode_0_nb.png" alt="Example of a 'Mode' value of 0"></td>
		<td width="50%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/truchet_mode_1_nb.png" alt="Example of a 'Mode' value of 1"></td>
	</tr>
	<tr>
		<th>Mode: <code>0</code></th>
		<th>Mode: <code>1</code></th>
	</tr>
	<tr>
		<td valign="top">Tiles are colored randomly</td>
		<td valign="top">Tiles are colored in pairs</td>
	</tr>
</table>
<!-- END -->

### Jitter

<!-- SAMPLE truchet jitter 3 -->
<table>
	<tr>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/truchet_jitter_0_nb.png" alt="Example of a 'Jitter' value of 0"></td>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/truchet_jitter_20_nb.png" alt="Example of a 'Jitter' value of 20"></td>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/truchet_jitter_100_nb.png" alt="Example of a 'Jitter' value of 100"></td>
	</tr>
	<tr>
		<th>Jitter: <code>0</code></th>
		<th>Jitter: <code>20</code></th>
		<th>Jitter: <code>100</code></th>
	</tr>
</table>
<!-- END -->

### Line Width

<!-- SAMPLE truchet linewidth 3 -->
<table>
	<tr>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/truchet_linewidth_0_nb.png" alt="Example of a 'Line Width' value of 0"></td>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/truchet_linewidth_1_nb.png" alt="Example of a 'Line Width' value of 1"></td>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/truchet_linewidth_2_nb.png" alt="Example of a 'Line Width' value of 2"></td>
	</tr>
	<tr>
		<th>Line Width: <code>0</code></th>
		<th>Line Width: <code>1</code></th>
		<th>Line Width: <code>2</code></th>
	</tr>
</table>
<!-- END -->

<!-- DW truchet -->
## Download
View the shaders below or [download the latest release](https://github.com/lachlanmcdonald/magicavoxel-shaders/releases):
- [brush/truchet](https://raw.githubusercontent.com/lachlanmcdonald/magicavoxel-shaders/master/shader/brush/truchet.txt)
<!-- END -->
