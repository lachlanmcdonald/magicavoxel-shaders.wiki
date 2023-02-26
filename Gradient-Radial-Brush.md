> The **gradient_radial** **[brush](Brush-Shaders)** generates different styles of gradients from the colors selected from the palette in a radial (circular) pattern.
>
> To generate linear gradients, see the [**Gradient**](Gradient-Brush) brush.

<!-- TOC -->
- [Parameters](#parameters)
  - [Mode](#mode)
  - [Direction](#direction)
  - [Dither](#dither)
  - [Flip](#flip)
  - [Scale](#scale)
  - [Power](#power)
<!-- END -->

## Parameters

Parameter | Description
--------- | -----------
**Mode**       | Gradient mode (see below)
**Direction**  | Direction and color selection of the gradient (see below)
**Flip**       | Used to flip the direction of noise on the X/Y axis
**X Position** | Center of the radial on the X-axis (relative to the selected **Direction**)
**Y Position** | Center of the radial on the Y-axis (relative to the selected **Direction**)
**Scale**      | Scale of the gradient
**Power**      | Power of the gradient. Lower values produce longer gradients (less contrast), and higher values produce shaper and shorter gradients (more contrast).
**Dither**     | Amount of dithering between each of the selected colors
**Seed**       | Global seed (not all modes are affected)

### Mode

<!-- SAMPLE gradient_radial mode 3 -->
<table>
	<tr>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/gradient_radial_mode_0_nb.png" alt="Example of a 'Mode' value of 0"></td>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/gradient_radial_mode_1_nb.png" alt="Example of a 'Mode' value of 1"></td>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/gradient_radial_mode_2_nb.png" alt="Example of a 'Mode' value of 2"></td>
	</tr>
	<tr>
		<th>Mode: <code>0</code></th>
		<th>Mode: <code>1</code></th>
		<th>Mode: <code>2</code></th>
	</tr>
	<tr>
		<td valign="top">Interweaved noise</td>
		<td valign="top">Random noise</td>
		<td valign="top">Randomised scanlines</td>
	</tr>
	<tr>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/gradient_radial_mode_3_nb.png" alt="Example of a 'Mode' value of 3"></td>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/gradient_radial_mode_4_nb.png" alt="Example of a 'Mode' value of 4"></td>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/gradient_radial_mode_5_nb.png" alt="Example of a 'Mode' value of 5"></td>
	</tr>
	<tr>
		<th>Mode: <code>3</code></th>
		<th>Mode: <code>4</code></th>
		<th>Mode: <code>5</code></th>
	</tr>
	<tr>
		<td valign="top">Even scanlines</td>
		<td valign="top">Waveform noise</td>
		<td valign="top">Ordered dithering (using a 4x4 Bayer Matrix)</td>
	</tr>
</table>
<!-- END -->

### Direction

<!-- SAMPLE gradient_radial direction 3 -->
<table>
	<tr>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/gradient_radial_direction_0.png" alt="Example of a 'Direction' value of 0"></td>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/gradient_radial_direction_1.png" alt="Example of a 'Direction' value of 1"></td>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/gradient_radial_direction_2.png" alt="Example of a 'Direction' value of 2"></td>
	</tr>
	<tr>
		<th>Direction: <code>0</code></th>
		<th>Direction: <code>1</code></th>
		<th>Direction: <code>2</code></th>
	</tr>
	<tr>
		<td valign="top"></td>
		<td valign="top"></td>
		<td valign="top"></td>
	</tr>
	<tr>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/gradient_radial_direction_3.png" alt="Example of a 'Direction' value of 3"></td>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/gradient_radial_direction_4.png" alt="Example of a 'Direction' value of 4"></td>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/gradient_radial_direction_5.png" alt="Example of a 'Direction' value of 5"></td>
	</tr>
	<tr>
		<th>Direction: <code>3</code></th>
		<th>Direction: <code>4</code></th>
		<th>Direction: <code>5</code></th>
	</tr>
	<tr>
		<td valign="top">Reverse gradient of Direction <code>0</code></td>
		<td valign="top">Reverse gradient of Direction <code>1</code></td>
		<td valign="top">Reverse gradient of Direction <code>2</code></td>
	</tr>
</table>
<!-- END -->

### Dither

<!-- SAMPLE gradient_radial dither 3 -->
<table>
	<tr>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/gradient_radial_dither_0_nb.png" alt="Example of a 'Dither' value of 0"></td>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/gradient_radial_dither_25_nb.png" alt="Example of a 'Dither' value of 25"></td>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/gradient_radial_dither_50_nb.png" alt="Example of a 'Dither' value of 50"></td>
	</tr>
	<tr>
		<th>Dither: <code>0</code></th>
		<th>Dither: <code>25</code></th>
		<th>Dither: <code>50</code></th>
	</tr>
</table>
<!-- END -->

### Flip

<!-- SAMPLE gradient_radial flip 3 -->
<table>
	<tr>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/gradient_radial_flip_0_nb.png" alt="Example of a 'Flip' value of 0"></td>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/gradient_radial_flip_1_nb.png" alt="Example of a 'Flip' value of 1"></td>
	</tr>
	<tr>
		<th>Flip: <code>0</code></th>
		<th>Flip: <code>1</code></th>
	</tr>
</table>
<!-- END -->

### Scale

<!-- SAMPLE gradient_radial scale 3 -->
<table>
	<tr>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/gradient_radial_scale_100_nb.png" alt="Example of a 'Scale' value of 100"></td>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/gradient_radial_scale_200_nb.png" alt="Example of a 'Scale' value of 200"></td>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/gradient_radial_scale_300_nb.png" alt="Example of a 'Scale' value of 300"></td>
	</tr>
	<tr>
		<th>Scale: <code>100</code></th>
		<th>Scale: <code>200</code></th>
		<th>Scale: <code>300</code></th>
	</tr>
</table>
<!-- END -->

### Power

<!-- SAMPLE gradient_radial power 3 -->
<table>
	<tr>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/gradient_radial_power_05_nb.png" alt="Example of a 'Power' value of 0.5"></td>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/gradient_radial_power_10_nb.png" alt="Example of a 'Power' value of 1.0"></td>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/gradient_radial_power_20_nb.png" alt="Example of a 'Power' value of 2.0"></td>
	</tr>
	<tr>
		<th>Power: <code>0.5</code></th>
		<th>Power: <code>1.0</code></th>
		<th>Power: <code>2.0</code></th>
	</tr>
</table>
<!-- END -->
