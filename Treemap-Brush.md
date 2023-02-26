> The **treemap** [brush](Brush-Shaders) generates a [treemap pattern](https://en.wikipedia.org/wiki/Treemapping) by randomly dividing the area until a limit on the number of iterations or size is reached.

<!-- TOC -->
- [Parameters](#parameters)
  - [Mode](#mode)
  - [Iterations](#iterations)
  - [Edge](#edge)
  - [Bias](#bias)
- [Download](#download)
<!-- END -->

## Parameters

Parameter | Description
--------- | -----------
**Mode**  | Color mode (see below)
**Direction**  | Facing direction
**Iterations**  | Maximum number of iterations to perform. The number of iterations affects the size of the pattern, with smaller iterations producing larger areas, and vice versa.
**Min Size**  | Attempt to enforce a minimum size to avoid narrow or tiny areas.
**Bias**  | Values closer to `0` bias towards the X-axis, and values closer to `100` bias towards the Y-axis. A value of `50` will produce a even bias betwee both axes.
**Edge**  | Adjusts the spacing between areas. A value of `0` results in no spacing.
**Seed**  | Global seed


### Mode

<!-- SAMPLE treemap mode 3 -->
<table>
	<tr>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/treemap_mode_0.png" alt="Example of a 'Mode' value of 0"></td>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/treemap_mode_1.png" alt="Example of a 'Mode' value of 1"></td>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/treemap_mode_2.png" alt="Example of a 'Mode' value of 2"></td>
	</tr>
	<tr>
		<th>Mode: <code>0</code></th>
		<th>Mode: <code>1</code></th>
		<th>Mode: <code>2</code></th>
	</tr>
	<tr>
		<td valign="top">Colors and heights are selected at random</td>
		<td valign="top">Color is selected based on the hight of each area</td>
		<td valign="top">Reverse of Mode <code>1</code></td>
	</tr>
	<tr>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/treemap_mode_3.png" alt="Example of a 'Mode' value of 3"></td>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/treemap_mode_4.png" alt="Example of a 'Mode' value of 4"></td>
	</tr>
	<tr>
		<th>Mode: <code>3</code></th>
		<th>Mode: <code>4</code></th>
	</tr>
	<tr>
		<td valign="top">Colors are distributed as a gradient</td>
		<td valign="top">Reverse of Mode <code>3</code></td>
	</tr>
</table>
<!-- END -->

### Iterations

<!-- SAMPLE treemap iterations 3 -->
<table>
	<tr>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/treemap_iterations_4.png" alt="Example of a 'Iterations' value of 4"></td>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/treemap_iterations_8.png" alt="Example of a 'Iterations' value of 8"></td>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/treemap_iterations_16.png" alt="Example of a 'Iterations' value of 16"></td>
	</tr>
	<tr>
		<th>Iterations: <code>4</code></th>
		<th>Iterations: <code>8</code></th>
		<th>Iterations: <code>16</code></th>
	</tr>
</table>
<!-- END -->

### Edge

<!-- SAMPLE treemap edge 2 -->
<table>
	<tr>
		<td width="50%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/treemap_edge_0.png" alt="Example of a 'Edge' value of 0"></td>
		<td width="50%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/treemap_edge_20.png" alt="Example of a 'Edge' value of 20"></td>
	</tr>
	<tr>
		<th>Edge: <code>0</code></th>
		<th>Edge: <code>20</code></th>
	</tr>
</table>
<!-- END -->

### Bias

<!-- SAMPLE treemap bias 3 -->
<table>
	<tr>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/treemap_bias_20.png" alt="Example of a 'Bias' value of 20"></td>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/treemap_bias_50.png" alt="Example of a 'Bias' value of 50"></td>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/treemap_bias_80.png" alt="Example of a 'Bias' value of 80"></td>
	</tr>
	<tr>
		<th>Bias: <code>20</code></th>
		<th>Bias: <code>50</code></th>
		<th>Bias: <code>80</code></th>
	</tr>
</table>
<!-- END -->

<!-- DW treemap -->
## Download
View the shaders below or [download the latest release](https://github.com/lachlanmcdonald/magicavoxel-shaders/releases):
- [brush/treemap](https://raw.githubusercontent.com/lachlanmcdonald/magicavoxel-shaders/master/shader/brush/treemap.txt)
<!-- END -->
