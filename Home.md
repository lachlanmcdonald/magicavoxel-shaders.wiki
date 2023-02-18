<!-- TOC -->
- [Brush Shaders](#brush-shaders)
- [Primitive Brush Shaders](#primitive-brush-shaders)
- [Volume Shaders](#volume-shaders)
- [Notes](#notes)
<!-- END -->

## Brush Shaders

> See: [How to use Brush Shaders](brush-shaders)

<!-- LIST list_brushes 140 -->
<table>
	<tr>
		<td valign="center" align="left"><a href="Brick-Brushes"><img width="140" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/icons2/bricks.png?cache=203" alt=""></a></td>
		<th valign="center" align="left"><a href="Brick-Brushes">Brick Brushes</a></th>
		<td valign="center">
			<p>Generates alternating rows of bricks or tiles</p>
		</td>
	</tr>
	<tr>
		<td valign="center" align="left"><a href="Noise-Brushes"><img width="140" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/icons2/cellular2D.png?cache=203" alt=""></a></td>
		<th valign="center" align="left"><a href="Noise-Brushes">Noise Brushes</a></th>
		<td valign="center">
			<p>Generates different types of noise</p>
			<p>
					<a href="Terrain">Terrain</a>
					&nbsp;&bull;&nbsp;
					<a href="Cellular2D-Noise-Brush">Cellular 2D Noise</a>
					&nbsp;&bull;&nbsp;
					<a href="Cellular3D-Noise-Brush">Cellular 3D Noise</a>
			</p>
		</td>
	</tr>
	<tr>
		<td valign="center" align="left"><a href="Gradient-Brush"><img width="140" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/icons2/gradient.png?cache=203" alt=""></a></td>
		<th valign="center" align="left"><a href="Gradient-Brush">Gradient Brush</a></th>
		<td valign="center">
			<p>Generates different styles of gradients</p>
		</td>
	</tr>
	<tr>
		<td valign="center" align="left"><a href="Gradient-Radial-Brush"><img width="140" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/icons2/gradient_radial.png?cache=203" alt=""></a></td>
		<th valign="center" align="left"><a href="Gradient-Radial-Brush">Radial Gradient Brush</a></th>
		<td valign="center">
			<p>Generates different styles of radial gradients</p>
		</td>
	</tr>
	<tr>
		<td valign="center" align="left"><a href="Grass-Brush"><img width="140" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/icons2/grass.png?cache=203" alt=""></a></td>
		<th valign="center" align="left"><a href="Grass-Brush">Grass Brush</a></th>
		<td valign="center">
			<p>Generates generates randomly protruding lines of voxels with a constant distribution</p>
		</td>
	</tr>
	<tr>
		<td valign="center" align="left"><a href="Grid-Brush"><img width="140" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/icons2/grid.png?cache=203" alt=""></a></td>
		<th valign="center" align="left"><a href="Grid-Brush">Grid Brush</a></th>
		<td valign="center">
			<p>Generates a grid pattern with variable thickness and spacing</p>
		</td>
	</tr>
	<tr>
		<td valign="center" align="left"><a href="Tiles-Brush"><img width="140" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/icons2/tiles.png?cache=203" alt=""></a></td>
		<th valign="center" align="left"><a href="Tiles-Brush">Tiles Brush</a></th>
		<td valign="center">
			<p>Generates a tile pattern</p>
		</td>
	</tr>
	<tr>
		<td valign="center" align="left"><a href="Puzzle-Tiles-Brush"><img width="140" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/icons2/tiles_puzzle.png?cache=203" alt=""></a></td>
		<th valign="center" align="left"><a href="Puzzle-Tiles-Brush">Puzzle Tile Brush</a></th>
		<td valign="center">
			<p>Generates a puzzle tile pattern</p>
		</td>
	</tr>
	<tr>
		<td valign="center" align="left"><a href="Uneven-Tiles-Brush"><img width="140" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/icons2/tiles_uneven.png?cache=203" alt=""></a></td>
		<th valign="center" align="left"><a href="Uneven-Tiles-Brush">Uneven Tile Brush</a></th>
		<td valign="center">
			<p>Generates an uneven tile pattern</p>
		</td>
	</tr>
	<tr>
		<td valign="center" align="left"><a href="Diagonal-Line-Brush"><img width="140" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/icons2/diagonal3.png?cache=203" alt=""></a></td>
		<th valign="center" align="left"><a href="Diagonal-Line-Brush">Diagonal Line Brush</a></th>
		<td valign="center">
			<p>Generates parallel 45° lines of alternating widths and colors</p>
		</td>
	</tr>
	<tr>
		<td valign="center" align="left"><a href="Weave-Brush"><img width="140" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/icons2/weave.png?cache=203" alt=""></a></td>
		<th valign="center" align="left"><a href="Weave-Brush">Weave Brush</a></th>
		<td valign="center">
			<p>Generates a weave pattern</p>
		</td>
	</tr>
	<tr>
		<td valign="center" align="left"><a href="Zigzag-Brushes"><img width="140" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/icons2/zigzag2.png?cache=203" alt=""></a></td>
		<th valign="center" align="left"><a href="Zigzag-Brushes">Zigzag Brushes</a></th>
		<td valign="center">
			<p>Generates zig-zag patterns</p>
		</td>
	</tr>
	<tr>
		<td valign="center" align="left"><a href="Truchet-Brush"><img width="140" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/icons2/truchet.png?cache=203" alt=""></a></td>
		<th valign="center" align="left"><a href="Truchet-Brush">Truchet Brush</a></th>
		<td valign="center">
			<p>Generates a truchet pattern</p>
		</td>
	</tr>
	<tr>
		<td valign="center" align="left"><a href="Treemap-Brush"><img width="140" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/icons2/treemap.png?cache=203" alt=""></a></td>
		<th valign="center" align="left"><a href="Treemap-Brush">Treemap Brush</a></th>
		<td valign="center">
			<p>Generates a treemap pattern</p>
		</td>
	</tr>
</table>
<!-- END -->

## Primitive Brush Shaders

> See: [How to use Brush Shaders](brush-shaders)

<!-- LIST list_primitives 140 -->
<table>
	<tr>
		<td valign="center" align="left"><a href="Prism-Brush"><img width="140" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/icons1/prism.png?cache=202" alt=""></a></td>
		<th valign="center" align="left"><a href="Prism-Brush">Prism Brush</a></th>
		<td valign="center">
			<p>Generates prisms, pyramids or tetrahedrons with straight or curved angles</p>
		</td>
	</tr>
	<tr>
		<td valign="center" align="left"><a href="Cylinder-Brush"><img width="140" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/icons1/cylinder.png?cache=202" alt=""></a></td>
		<th valign="center" align="left"><a href="Cylinder-Brush">Cylinder Brush</a></th>
		<td valign="center">
			<p>Generates cylinders and tubes</p>
		</td>
	</tr>
	<tr>
		<td valign="center" align="left"><a href="Stairs-Brushes"><img width="140" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/icons1/stairs.png?cache=202" alt=""></a></td>
		<th valign="center" align="left"><a href="Stairs-Brushes">Stairs Brushes</a></th>
		<td valign="center">
			<p>Generates a slope of stairs</p>
			<p>
					<a href="stairs">stairs</a>
					&nbsp;&bull;&nbsp;
					<a href="stairs_runs">stairs_runs</a>
					&nbsp;&bull;&nbsp;
					<a href="stairs_stringer">stairs_stringer</a>
			</p>
		</td>
	</tr>
	<tr>
		<td valign="center" align="left"><a href="Greeble-Brushes"><img width="140" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/icons1/greebles.png?cache=202" alt=""></a></td>
		<th valign="center" align="left"><a href="Greeble-Brushes">Greeble Brushes</a></th>
		<td valign="center">
			<p>Generates greebles</p>
			<p>
					<a href="greebles1">greebles1</a>
					&nbsp;&bull;&nbsp;
					<a href="greebles2">greebles2</a>
			</p>
		</td>
	</tr>
</table>
<!-- END -->

## Volume Shaders
- [How to use Volume Shaders](volume-shaders)

<!-- LIST list_volumes 140 -->
<table>
	<tr>
		<td valign="center" align="left"><a href="Knife"><img width="140" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/icons2/knife.png" alt=""></a></td>
		<th valign="center" align="left"><a href="Knife">Knife</a></th>
		<td valign="center">
			<p>Removes voxels and shuffles to fill the remaining space.</p>
		</td>
	</tr>
	<tr>
		<td valign="center" align="left"><a href="Heightmap"><img width="140" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/icons2/heightmap.png" alt=""></a></td>
		<th valign="center" align="left"><a href="Heightmap">Heightmap</a></th>
		<td valign="center">
			<p>Transforms a 2D height-map texture into a 3D volume</p>
		</td>
	</tr>
	<tr>
		<td valign="center" align="left"><a href="Erode"><img width="140" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/icons2/erode.png" alt=""></a></td>
		<th valign="center" align="left"><a href="Erode">Erode</a></th>
		<td valign="center">
			<p>Erodes selected colors using a noise texture</p>
		</td>
	</tr>
	<tr>
		<td valign="center" align="left"><a href="Grass-Fit"><img width="140" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/icons2/grass_fit.png" alt=""></a></td>
		<th valign="center" align="left"><a href="Grass-Fit">Grass Fit</a></th>
		<td valign="center">
			<p>Generates generates randomly protruding lines of voxels with a constant distribution</p>
		</td>
	</tr>
	<tr>
		<td valign="center" align="left"><a href="slices"><img width="140" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/icons1/slice.png" alt=""></a></td>
		<th valign="center" align="left"><a href="slices">Slices</a></th>
		<td valign="center">
			<p>Removes a segment of the volume and shuffles voxels to fill its place</p>
		</td>
	</tr>
	<tr>
		<td valign="center" align="left"><a href="case"><img width="140" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/icons1/case.png" alt=""></a></td>
		<th valign="center" align="left"><a href="case">Case</a></th>
		<td valign="center">
			<p>Surrounds/encases voxels</p>
		</td>
	</tr>
	<tr>
		<td valign="center" align="left"><a href="pyramid"><img width="140" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/icons1/pyramid.png" alt=""></a></td>
		<th valign="center" align="left"><a href="pyramid">Pyramid</a></th>
		<td valign="center">
			<p>Iteratively generate a pyramid</p>
		</td>
	</tr>
	<tr>
		<td valign="center" align="left"><a href="sand"><img width="140" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/icons1/sand.png" alt=""></a></td>
		<th valign="center" align="left"><a href="sand">Sand</a></th>
		<td valign="center">
			<p>Iteratively generate jagged voxels; i.e. piles of sand or cliffs</p>
		</td>
	</tr>
	<tr>
		<td valign="center" align="left"><a href="outline"><img width="140" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/icons1/outline.png" alt=""></a></td>
		<th valign="center" align="left"><a href="outline">Outline</a></th>
		<td valign="center">
			<p>Creates an outline where voxels meet a voxel of a different color</p>
		</td>
	</tr>
	<tr>
		<td valign="center" align="left"><a href="Soil-&-Cover"><img width="140" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/icons1/soil.png" alt=""></a></td>
		<th valign="center" align="left"><a href="Soil-&-Cover">Soil &amp; Cover</a></th>
		<td valign="center">
			<p>Generates voxels above other voxels; i.e. snow or grass</p>
			<p>
					<a href="Soil">Soil</a>
					&nbsp;&bull;&nbsp;
					<a href="Cover">Cover</a>
			</p>
		</td>
	</tr>
	<tr>
		<td valign="center" align="left"><a href="noise"><img width="140" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/icons1/noise.png" alt=""></a></td>
		<th valign="center" align="left"><a href="noise">Noise</a></th>
		<td valign="center">
			<p>Randomly generates noise of a specified size within a range of colors</p>
		</td>
	</tr>
	<tr>
		<td valign="center" align="left"><a href="random"><img width="140" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/icons1/random.png" alt=""></a></td>
		<th valign="center" align="left"><a href="random">Random</a></th>
		<td valign="center">
			<p>Randomly generates noise with a set threshold</p>
		</td>
	</tr>
	<tr>
		<td valign="center" align="left"><a href="flood"><img width="140" src="https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders/icons1/flood.png" alt=""></a></td>
		<th valign="center" align="left"><a href="flood">Flood</a></th>
		<td valign="center">
			<p>Generates a flood effect</p>
		</td>
	</tr>
</table>
<!-- END -->

## Notes

- [Shaders in MagicaVoxel](Shaders-in-MagicaVoxel)
- [Terms](terms)
- [Commands](Commands)
