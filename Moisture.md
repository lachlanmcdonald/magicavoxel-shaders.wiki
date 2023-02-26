> The **`moisture`** shader updates nearby voxels to a target colour, creating the effect of downward-streaks (such as moss or  water damage) or upward-streaks (such as burn marks or surface dirt.)

<!-- TOC -->
- [Parameters](#parameters)
  - [Direction & Flip](#direction--flip)
  - [Scale](#scale)
  - [Min & Max Length](#min--max-length)
  - [Jitter](#jitter)
<!-- END -->

## Parameters

Parameter | Description
--------- | -----------
**Target Color** | Color where streaks should appear (will be replaced) 
**Direction** | `0` for downward streaks, `1` for upward streaks
**Min Length** | Minimum streak length 
**Max Length** | Maximum streak length 
**Scale** | Scale of the noise pattern 
**Flip** | Reverse the palette order 
**Jitter** | Additional color noise 
**Seed** | Global seed 

### Direction & Flip

<!-- SAMPLE moisture direction 3 -->
<table>
	<tr>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/moisture_direction_0.png" alt=""></td>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/moisture_direction_0_flip_0.png" alt=""></td>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/moisture_direction_0_flip_1.png" alt=""></td>
	</tr>
	<tr>
		<td valign="top">Input</td>
		<td valign="top">Direction <code>0</code><br>Flip <code>0</code></td>
		<td valign="top">Direction <code>0</code><br>Flip <code>1</code></td>
	</tr>
	<tr>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/moisture_direction_1.png" alt=""></td>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/moisture_direction_1_flip_0.png" alt=""></td>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/moisture_direction_1_flip_1.png" alt=""></td>
	</tr>
	<tr>
		<td valign="top">Input</td>
		<td valign="top">Direction <code>1</code><br>Flip <code>0</code></td>
		<td valign="top">Direction <code>1</code><br>Flip <code>1</code></td>
	</tr>
</table>
<!-- END -->

### Scale

<!-- SAMPLE moisture scale 3 -->
<table>
	<tr>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/moisture_scale_1.png" alt="Example of a 'Scale' value of 1"></td>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/moisture_scale_5.png" alt="Example of a 'Scale' value of 5"></td>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/moisture_scale_10.png" alt="Example of a 'Scale' value of 10"></td>
	</tr>
	<tr>
		<th>Scale: <code>1</code></th>
		<th>Scale: <code>5</code></th>
		<th>Scale: <code>10</code></th>
	</tr>
</table>
<!-- END -->

### Min & Max Length

<!-- SAMPLE moisture lengths 3 -->
<table>
	<tr>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/moisture_min_4_max_8.png" alt=""></td>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/moisture_min_12_max_24.png" alt=""></td>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/moisture_min_2_max_40.png" alt=""></td>
	</tr>
	<tr>
		<td valign="top">Min Length <code>4</code><br>Max Length <code>8</code></td>
		<td valign="top">Min Length <code>12</code><br>Max Length <code>24</code></td>
		<td valign="top">Min Length <code>2</code><br>Max Length <code>40</code></td>
	</tr>
</table>
<!-- END -->

### Jitter

<!-- SAMPLE moisture jitter 3 -->
<table>
	<tr>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/moisture_jitter_0.png" alt="Example of a 'Jitter' value of 0"></td>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/moisture_jitter_5.png" alt="Example of a 'Jitter' value of 5"></td>
		<td width="33.33%"><img width="100%" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/0.14.0/moisture_jitter_10.png" alt="Example of a 'Jitter' value of 10"></td>
	</tr>
	<tr>
		<th>Jitter: <code>0</code></th>
		<th>Jitter: <code>5</code></th>
		<th>Jitter: <code>10</code></th>
	</tr>
</table>
<!-- END -->
