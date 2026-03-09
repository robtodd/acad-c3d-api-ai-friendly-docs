This class encapsulates a GridSurface.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      RXObject\
        Drawable\
          DBObject\
            Entity\
              Curve\
                Entity\
                  [Autodesk.Civil.DatabaseServicesEntity](Entity.md)\
                    [Autodesk.Civil.DatabaseServicesSurface](Surface.md)\
                      Autodesk.Civil.DatabaseServicesGridSurface\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class GridSurface : Surface,
	IGridSurface, ITerrainSurface
```

#### VB

```
Public NotInheritable Class GridSurface
	Inherits Surface
	Implements IGridSurface, ITerrainSurface
```

#### C++

```
public ref class GridSurface sealed : public Surface,
	IGridSurface, ITerrainSurface
```

The GridSurface type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Analysis](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/97e50f0e-5861-f4cc-4008-1cec2cca0592.htm) | Gets a SurfaceAnalysis object that exposes the surface analysis properties for the Surface.  (Inherited from [Surface](Surface.md)) |
|  | [Application](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6c8eb140-7eee-7c6f-e283-52289fa12db1.htm) | Gets the Application. Not currently implemented.  (Inherited from [Entity](Entity.md)) |
|  | [AutoRebuild](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/07e9799f-7ec6-d387-9ce3-ddc335fe4daf.htm) | Gets or sets whether to rebuild the surface when surface definition is changed.  (Inherited from [Surface](Surface.md)) |
|  | [BoundariesDefinition](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f6d195dd-ef0e-de09-be73-8e5022b74d12.htm) | Gets the collection of boundaries associated with the Surface.  (Inherited from [Surface](Surface.md)) |
|  | [BuildOptions](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/faaffa66-7b1d-6501-f4a6-5b677aa26ba8.htm) | Gets an object that encapsulates options applied to building or re-building a Surface.  (Inherited from [Surface](Surface.md)) |
|  | [Cells](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/995ddc89-f13b-785c-719d-05de9e2ae19a.htm) | Gets all visible cells in the GridSurface. |
|  | [DEMFilesDefinition](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e607b3dd-d635-0b39-46ab-89f5d36c5657.htm) |  |
|  | [Description](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/751d9a84-e54f-fe00-8ed3-fcd5e0a052f1.htm) | Gets or sets the Entity object's description.  (Inherited from [Entity](Entity.md)) |
|  | [DisplayName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2629052f-fc61-f600-baa0-f5bc5ba3e4c7.htm) | Gets the Entity object's display name.  (Inherited from [Entity](Entity.md)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/af463576-0cf6-322d-27b6-7eb56f9e669f.htm) | Gets the Document. Not currently implemented.  (Inherited from [Entity](Entity.md)) |
|  | [FingerPrint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ae0e32a3-5a2e-2e79-5ea4-0fb99e170476.htm) | Gets or sets FingerPrint of the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [FolderId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b239e15-c3a2-eda5-2a3a-5c9c40d54078.htm) | Gets the folder ObjectId of the Entity Returns ObjectId::Null if the Entity is located in root folder  (Inherited from [Entity](Entity.md)) |
|  | [HasSnapshot](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b2f6759b-9aa5-64ea-20a5-672f65933ac1.htm) | Gets a boolean value that specifies whether the surface has a snapshot.  (Inherited from [Surface](Surface.md)) |
|  | [IsCWSReferenceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/baa311eb-b969-c6a7-36fb-35b50fec725e.htm) | Gets whether the Entity is a Civil Worksharing reference object. A Civil Worksharing reference object is a Civil object shared to Shared Space. It is not editable. But it can be updated to the new version in the Shared Space.  (Inherited from [Entity](Entity.md)) |
|  | [IsCWSSourceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a4314eed-319f-dcb5-71df-2c94f905762a.htm) | Gets whether the Entity is a Civil Worksharing source object. A Civil Worksharing source object is a Civil object shared to Shared Space. It is editable and can be updated to Shared Space.  (Inherited from [Entity](Entity.md)) |
|  | [IsLevelOfDetailEnabled](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/94e3c380-0b44-65e0-1e38-c107f915c7fc.htm) | Gets or sets whether to reduced level of Detail.  (Inherited from [Surface](Surface.md)) |
|  | [IsOutOfDate](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4fda1bc0-8fb6-6889-460d-01c9badd1920.htm) | Gets whether this surface is out-of-date.  (Inherited from [Surface](Surface.md)) |
|  | [IsPartialReferenceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/230a34c2-321a-1d9e-410f-6b68cd8b9e00.htm) | Gets whether the surface is partial reference surface.  (Inherited from [Entity](Entity.md)) |
|  | [IsReadOnlyReferenceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b13576f-032f-00cb-6608-e8d296d4aff2.htm) | Gets whether the Entity is a readonly reference object. A readonly reference object is either a data shortcut referece object or a Civil Worksharing reference object.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferencedSourceExisting](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fe81e385-4784-0d7e-5f43-62b35e998727.htm) | For reference object (IsReferenceObject == true), it will try to get its source entity while opening a drawing. This indicates whether the reference object has source entity.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferenceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fe937bd1-a2fb-247f-77dd-bc9792126591.htm) | Gets whether the Entity is a reference object. A reference object is located in another drawing, and linked using a data shortcut or Vault. If the entity is native to the current drawing this property returns false; if it is being referenced via data shortcuts or AutoCAD Vault it returns true.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferenceStale](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/68011554-3b75-81b6-8b4a-d44de36e91c2.htm) | For reference objects (IsReferenceObject == true), gets whether the Entity object's reference is stale.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferenceSubObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ec05972c-a5c2-60a0-4d73-e1e090481e43.htm) | For reference objects (IsReferenceObject == true), gets whether the Entity is a reference subobject. For example, when iterating through the structure of a pipe network referenced from another drawing, this property is true for each entity.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferenceValid](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/14ccd879-453f-ac71-9ee7-9ea6aa76f24f.htm) | For reference objects (IsReferenceObject == true), gets whether the Entity object's reference is valid.  (Inherited from [Entity](Entity.md)) |
|  | [IsSnapshotOutOfDate](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e14035e8-ba47-ad8d-4b29-ca19b85ef400.htm) | Gets whether the snapshot in the surface is out-of-date.  (Inherited from [Surface](Surface.md)) |
|  | [IsUsed](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/58470582-4e3c-e5af-7ca7-6e63c595c5e9.htm) | Gets whether the style is used by other objects in the current drawing.  (Inherited from [Entity](Entity.md)) |
|  | [IsVolumeSurface](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ffdc0146-fc92-9a51-8359-01b05d44a153.htm) | Gets whether the surface is a volume surface.  (Inherited from [Surface](Surface.md)) |
|  | [Lock](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0ac906d9-242d-ff62-d40a-475d92bc52aa.htm) | Gets or sets whether the Civil 3D GUI shows this surface as locked.  (Inherited from [Surface](Surface.md)) |
|  | [Masks](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9f178600-891e-faac-2b0f-ec4509f60e0f.htm) | Gets all the masks in the Surface.  (Inherited from [Surface](Surface.md)) |
|  | [Name](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/124ec750-1b7b-7c09-e65d-5967901a0606.htm) | Gets or sets the Entity object's name.  (Inherited from [Entity](Entity.md)) |
|  | [Operations](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/42b788b3-714e-c3cd-99ec-02e8ac71fa7c.htm) | Gets the operation list for the Surface.  (Inherited from [Surface](Surface.md)) |
|  | [OriginationType](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b84d4693-e9ee-f593-c667-58b0b1d67256.htm) | Gets origination type which indicates the surface is created from a Corridor or Grading.  (Inherited from [Surface](Surface.md)) |
|  | [PartialReferenceBoundaryManager](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b2a0e0e4-0d2a-5aef-ec95-85dd262c5338.htm) | Provides access to the manager for partial reference boundaries.  (Inherited from [Surface](Surface.md)) |
|  | [ShowToolTip](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c92ebb30-3209-0eb4-00f6-5fe43986f900.htm) | Gets or sets whether to show tooltips for the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [StyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6414811b-e4bd-f946-3ea0-0dc8b7dd4dbf.htm) | Sets the Surface's style Id.  (Inherited from [Surface](Surface.md)) |
|  | [StyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b642b40-2d4b-1d6b-ed7d-97cd645ade91.htm) | Gets or sets the Entity object's style name.  (Inherited from [Entity](Entity.md)) |
|  | [Vertices](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a21d95f4-940a-3f66-087a-4ac485b29452.htm) | Gets all visible vertices in the GridSurface. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [AddPoint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8db60a35-5046-ee1e-239b-1595560708bd.htm) | Adds a point to the GridSurface. |
|  | [ComputeFingerPrint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cb83fa6b-3ad5-fb58-59d8-b6d75ecc0da9.htm) | Compute FingerPrint of the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [Create(Database, String, Double, Double, Double)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/04cabf5a-799e-e469-719c-0c2e2b79988e.htm) | Creates a new instance of a GridSurface and adds it to the specified database. |
|  | [Create(String, Double, Double, Double, ObjectId)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/82385197-497f-5d60-60fb-29d335f9f1c0.htm) | Creates a new instance of a GridSurface and adds it to the database that contains styleId. |
|  | [CreateFromDEM(Database, String)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/74472950-fcb4-17c8-ca8d-580e3892483d.htm) | Creates a new instance of a GridSurface from a DEM file and adds it to the specified database. |
|  | [CreateFromDEM(String, ObjectId)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b69715e8-f944-6d01-87ef-087510b4072a.htm) | Creates a new instance of a GridSurface from a DEM file and adds it to the database that contains styleId. |
|  | [CreateSnapshot](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f353eb67-d852-6b49-ef7f-a47e0fd22906.htm) | Creates a snapshot that contains the current state of points and triangles resulting from previous Surface operations. A snapshot can improve the performance of Surface builds from subsequent operations.  (Inherited from [Surface](Surface.md)) |
|  | [DeleteLine](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ab29e13b-7b2f-0c3a-bbab-6affcf3ee68b.htm) | Deletes a line from the GridSurface object. |
|  | [DeleteLines](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3cfef5ea-eddc-9dee-6b86-ee532bdf7e15.htm) | Deletes multiple lines from the GridSurface object. |
|  | [DeletePoint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/09c16df3-6d0f-1444-b1b8-96db81352bc5.htm) | Deletes a point from the GridSurface object. |
|  | [DeletePoints](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ea1d5e51-d3cf-2232-333f-27689b7e34c8.htm) | Deletes multiple points from the GridSurface object. |
|  | [ExportToDEM(String, String, Double, ExportDetermineElevationType)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6a2875ee-6dd8-8b67-9cac-bc4c15240b4b.htm) | Exports the Surface to a DEM file.  (Inherited from [Surface](Surface.md)) |
|  | [ExportToDEM(String, String, Double, ExportDetermineElevationType, Boolean, Single)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a5752b4b-0443-9830-c4df-b07717df59a6.htm) | Exports the surface to a DEM file, with an optional custom value for null elevation.  (Inherited from [Surface](Surface.md)) |
|  | [ExtractBorder](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1d3289f4-c7a7-ac07-8de6-e8ecb44621f6.htm) | Extracts the surface border information from the terrain surface. |
|  | [ExtractContours(Double)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8e407fd8-51a2-69ad-13aa-d3a7ccab080f.htm) | Extracts the surface contour information from the terrain surface at a specified elevation interval. |
|  | [ExtractContours(Double, ContourSmoothingType, Int32)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/faaa6c45-2ca4-0534-90c5-d430b8401bb7.htm) | Extracts the surface contour information from the terrain surface at a specified elevation interval with smoothing. |
|  | [ExtractContours(Double, Double, Double)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fcca061f-fc50-5699-309e-b8ea1a1908ae.htm) | Extracts the surface contour information from the terrain surface at a specified elevation range and interval. |
|  | [ExtractContours(Double, Double, Double, ContourSmoothingType, Int32)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/65028a90-41c9-e07f-9c98-ec321ccae3a5.htm) | Extracts the surface contour information from the terrain surface at a specified elevation range and interval with smoothing. |
|  | [ExtractContoursAt(Double)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/caca676e-6389-6227-58e6-22f8c42d5221.htm) | Extracts the surface contour information from the terrain surface at a specified elevation. |
|  | [ExtractContoursAt(Double, ContourSmoothingType, Int32)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e490f5b4-d5dd-8146-b64a-8a74109d0edd.htm) | Extracts the surface contour information from the terrain surface at a specified elevation with smoothing. |
|  | [ExtractGridded](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7f543ecc-0e86-190e-184a-8c9dae3079a2.htm) | Extracts the surface grid information from the terrain surface. |
|  | [ExtractMajorContours(SurfaceExtractionSettingsType)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/410445fa-0024-5dde-50f0-0178e0079d76.htm) | Extracts the surface major contour information from the terrain surface. |
|  | [ExtractMajorContours(SurfaceExtractionSettingsType, ContourSmoothingType, Int32)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c59d068c-cb60-7011-7938-74adbdd7e166.htm) | Extracts the surface major contour information from the terrain surface. |
|  | [ExtractMinorContours(SurfaceExtractionSettingsType)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1618232a-15bf-eced-b3e8-4be96ec1865f.htm) | Extracts the surface minor contour information from the terrain surface. |
|  | [ExtractMinorContours(SurfaceExtractionSettingsType, ContourSmoothingType, Int32)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2708fc5b-d21e-ace5-d39e-df63e8616609.htm) | Extracts the surface minor contour information from the terrain surface. |
|  | [ExtractWatershed](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9fff4907-5295-449e-e5cf-606ff375298a.htm) | Extracts the surface watershed information from the terrain surface. |
|  | [FindCellAtXY](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/419d67f8-a8f9-3d49-f8cd-e986d4061d15.htm) | Finds the grid cell containing location (x, y). |
|  | [FindDirectionAtXY](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/41133b36-f826-6cf1-ea52-5a556458f81a.htm) | Gets the direction of the Surface at the specified location (x, y).  (Inherited from [Surface](Surface.md)) |
|  | [FindEdgeAtXY](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c9e20511-5c0d-2e18-5143-eec7e753d8e6.htm) | Finds out the closest GridSurfaceEdge near location (x, y). |
|  | [FindElevationAtXY](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d280ff4f-4c4b-f910-7a27-0e787a43448f.htm) | Gets the elevation of the Surface at the specified location (x, y).  (Inherited from [Surface](Surface.md)) |
|  | [FindPointsAlongLine](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/962a65c6-6412-b394-032e-ab337e4cb6f1.htm) | Gets the points on the surface along the specified line segment.  (Inherited from [Surface](Surface.md)) |
|  | [FindSlopeAtXY](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e5c36ead-3bfd-3d7c-a9cd-4e685ebcaede.htm) | Gets the slope of the Surface at the specified location (x, y).  (Inherited from [Surface](Surface.md)) |
|  | [FindVertexAtXY](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d0c37370-b7d3-e016-e780-31a19a7174c2.htm) | Finds out the closest GridSurfaceVertex near location (x, y). |
|  | [GetBoundedVolumes(Point3dCollection)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/00997bc6-c556-37ec-1d9a-1d4a4eaaa9c6.htm) | Calculates the volume of an area defined by several points.  (Inherited from [Surface](Surface.md)) |
|  | [GetBoundedVolumes(Point3dCollection, Double)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a92d548d-c6f2-2b6a-75fb-05132034b390.htm) | Calculate the volume of an area defined by several points.  (Inherited from [Surface](Surface.md)) |
|  | [GetCells](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cdafc531-a75e-af07-2a8a-4d24207f248a.htm) | Gets all cells in the GridSurface. |
|  | [GetGeneralProperties](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7c4ef3db-a36c-e306-4664-3fb67f388f08.htm) | Gets the general properties of the surface.  (Inherited from [Surface](Surface.md)) |
|  | [GetGridProperties](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/db987577-68ba-5911-87d3-d9602c76c8a9.htm) | Gets the Grid properties of the surface. |
|  | [GetIntersectionPoint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5fe781e7-9605-cf6f-e158-128acc988e5a.htm) | Gets the intersection point with surface by the specified point and vector.  (Inherited from [Surface](Surface.md)) |
|  | [GetReferenceInfo](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e00188ee-9ed6-8663-c7f5-cbc64fdc2399.htm) | For Data Shortcut reference entity (IsReferenceObject == true), gets the entity's reference information.  (Inherited from [Entity](Entity.md)) |
|  | [GetTerrainProperties](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ed5c7f4c-8e60-aa04-53cf-2edca77db5b6.htm) | Gets the Terrain properties of the surface. |
|  | [GetVertices](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/322bdfb4-53ec-c6b3-5871-8b693b2503c5.htm) | Gets all vertices in the GridSurface. |
|  | [RaisePoints](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/759f7f43-1564-dbc7-4f42-03e85984f24f.htm) | Raises or lowers multiple points in the GridSurface object. |
|  | [RaiseSurface](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/54cf6edb-cecb-d8db-280c-990e8fb22ca4.htm) | Raises or lowers the surface. |
|  | [Rebuild](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9cff6ee7-dd4a-24d5-6f93-d69ee4eb02d4.htm) | Rebuilds the surface by processing all the operations one by one in the list.  (Inherited from [Surface](Surface.md)) |
|  | [RebuildSnapshot](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f90f996a-7889-d99b-eacb-80d2d9fc3d2a.htm) | Rebuilds the snapshot for the surface.  (Inherited from [Surface](Surface.md)) |
|  | [RemoveSnapshot](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/24ca15c9-24d8-8d55-c05f-06778323991b.htm) | Removes the existing snapshot for the surface.  (Inherited from [Surface](Surface.md)) |
|  | [SampleElevations(ObjectId)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5c2d4606-dd4d-1507-4d45-d14ace51ecc9.htm) | Gets the sampled points along a curve entity. |
|  | [SampleElevations(Point3d, Point3d)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/318125f0-9475-b202-d491-b951c51bd43c.htm) |  |
|  | [SetPointElevation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f48c2023-3591-040a-0f8d-1f209b0dfe05.htm) | Sets the elevation of a point in the GridSurface object. |
|  | [SetPointsElevation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fcea0847-8859-94ba-c79c-ccbe61e031da.htm) | Sets the elevation of multiple points in the GridSurface object. |

## Remarks

A grid surface is made up from points that lie on a regular grid, for example Digital Elevation Models (DEMs).

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
