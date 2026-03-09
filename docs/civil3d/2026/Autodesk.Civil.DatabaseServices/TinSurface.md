This class encapsulates a Triangle Irregular Network (TIN) surface.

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
                      Autodesk.Civil.DatabaseServicesTinSurface\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class TinSurface : Surface,
	ITinSurface, ITerrainSurface
```

#### VB

```
Public NotInheritable Class TinSurface
	Inherits Surface
	Implements ITinSurface, ITerrainSurface
```

#### C++

```
public ref class TinSurface sealed : public Surface,
	ITinSurface, ITerrainSurface
```

The TinSurface type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Analysis](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/97e50f0e-5861-f4cc-4008-1cec2cca0592.htm) | Gets a SurfaceAnalysis object that exposes the surface analysis properties for the Surface.  (Inherited from [Surface](Surface.md)) |
|  | [Application](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6c8eb140-7eee-7c6f-e283-52289fa12db1.htm) | Gets the Application. Not currently implemented.  (Inherited from [Entity](Entity.md)) |
|  | [AutoRebuild](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/07e9799f-7ec6-d387-9ce3-ddc335fe4daf.htm) | Gets or sets whether to rebuild the surface when surface definition is changed.  (Inherited from [Surface](Surface.md)) |
|  | [BoundariesDefinition](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f6d195dd-ef0e-de09-be73-8e5022b74d12.htm) | Gets the collection of boundaries associated with the Surface.  (Inherited from [Surface](Surface.md)) |
|  | [BreaklinesDefinition](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5897aaea-ff18-097a-ffda-25e84385826d.htm) | Gets the definition of breaklines associated with the surface. |
|  | [BuildOptions](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/faaffa66-7b1d-6501-f4a6-5b677aa26ba8.htm) | Gets an object that encapsulates options applied to building or re-building a Surface.  (Inherited from [Surface](Surface.md)) |
|  | [ContoursDefinition](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/985e148c-e5aa-eebd-6be0-80449768a725.htm) | Gets the definition of contours associated with the surface. |
|  | [DEMFilesDefinition](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/bd29e3d8-af1a-4e32-ea31-8605c50e8585.htm) |  |
|  | [Description](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/751d9a84-e54f-fe00-8ed3-fcd5e0a052f1.htm) | Gets or sets the Entity object's description.  (Inherited from [Entity](Entity.md)) |
|  | [DisplayName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2629052f-fc61-f600-baa0-f5bc5ba3e4c7.htm) | Gets the Entity object's display name.  (Inherited from [Entity](Entity.md)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/af463576-0cf6-322d-27b6-7eb56f9e669f.htm) | Gets the Document. Not currently implemented.  (Inherited from [Entity](Entity.md)) |
|  | [DrawingObjectsDefinition](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0f450ccc-5abf-1573-8775-936b3a9165fe.htm) | Gets the definition of drawing objects associated with the surface. |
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
|  | [PointFilesDefinition](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/696ce66c-d668-23dc-e604-a1fb79612659.htm) | Gets the definition of point files associated with the surface. |
|  | [PointGroupsDefinition](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f1a4c4b2-b88b-8f01-d3ff-702a9b812a8a.htm) | Gets the definition of point groups associated with the surface. |
|  | [ShowToolTip](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c92ebb30-3209-0eb4-00f6-5fe43986f900.htm) | Gets or sets whether to show tooltips for the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [StyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6414811b-e4bd-f946-3ea0-0dc8b7dd4dbf.htm) | Sets the Surface's style Id.  (Inherited from [Surface](Surface.md)) |
|  | [StyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b642b40-2d4b-1d6b-ed7d-97cd645ade91.htm) | Gets or sets the Entity object's style name.  (Inherited from [Entity](Entity.md)) |
|  | [SurveyQueriesAddFigureDefinition](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2dfc238f-5ae2-064d-27ee-91deb53fd5cb.htm) | Gets the definition for figure survey adding queries associated with the surface. |
|  | [SurveyQueriesAddPointDefinition](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/26501961-e90f-6266-5bd6-5a179f119cfc.htm) | Gets the definition for survey point adding queries associated with the surface. |
|  | [Triangles](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3251f25f-8f45-90d6-5c48-ccc4c31f8fc0.htm) | Gets all the visible triangles in the TinSurface. |
|  | [Vertices](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d775302a-0366-82e5-b806-eec5e0840906.htm) | Gets all the visible vertices in the TinSurface. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [AddLine](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4329afd4-a690-ca51-1589-418960a21baa.htm) | Adds a line to the TinSurface object. |
|  | [AddVertex(Point2d)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/889f7cef-9682-58c7-6a0f-09c81bdd5441.htm) | Adds a vertex to the TinSurface object. |
|  | [AddVertex(Point3d)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3f663524-9528-4ef1-9a65-d471f8a7be92.htm) | Adds a vertex to the TinSurface object. |
|  | [AddVertices(Point2dCollection)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/aaefae54-21bb-8b82-f6d1-4d48e15ea65a.htm) | Adds multiple vertices to the TinSurface object. |
|  | [AddVertices(Point3dCollection)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a36eef1e-e3b4-24ff-0f04-a156b56d79fa.htm) | Adds multiple vertices to the TinSurface object. |
|  | [ComputeFingerPrint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cb83fa6b-3ad5-fb58-59d8-b6d75ecc0da9.htm) | Compute FingerPrint of the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [Create(Database, String)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f9e843fd-9d4a-28aa-bef1-3af838dce211.htm) | Creates a new instance of a TinSurface and adds it to the specified database. |
|  | [Create(String, ObjectId)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7180f40a-89d3-a5f2-499c-e81149683485.htm) | Creates a new instance of a TinSurface and adds it to the database that contains styleId. |
|  | [CreateByCropping(Database, String, ObjectId, Point2dCollection)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/161caa88-a665-0531-fb99-5849348824a2.htm) | Creates a new TinSurface by cropping from an existing source TinSurface, and then inserts the new surface into another drawing. You must specify the cropped area with at least 3 points. |
|  | [CreateByCropping(Database, String, ObjectId, Point3dCollection)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7154a7a8-6129-30ed-5708-ea4ada2b3e90.htm) | Creates a new TinSurface by cropping from an existing source TinSurface, and then inserts the new surface into another drawing. You must specify at least 3 points as the cropped area. |
|  | [CreateByCropping(Database, String, ObjectId, ObjectIdCollection, Point2d)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ee26b10f-b5df-7cf2-ddc4-0d101fcc460d.htm) | Creates a new TinSurface by cropping from a source TinSurface, and then inserts the new surface into another drawing. You must specify a cropped area with at least one AutoCAD drawing object. |
|  | [CreateFromCorridorSurface](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c2596418-3e98-ecdd-044b-82da03ee0d44.htm) | Creates a new TinSurface from corridor surface. |
|  | [CreateFromIMX](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b2c16dfd-b1ad-94aa-541d-7fb744dcdfc8.htm) | Creates a new instance of a TinSurface from a specified IMX file to the specified database. |
|  | [CreateFromLandXML(Database, String, String)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e3344531-c49f-503d-1a47-d26ff98faf21.htm) | **Obsolete.**  Creates a new instance of a TinSurface from a specified LandXML file, and adds it to the specified database. |
|  | [CreateFromLandXML(Database, String, String, String)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4a04d390-a064-0741-9bca-f09420de77a5.htm) | Creates a new instance of a TinSurface from a specified surface in the LandXML file, and adds it to the specified database. If the specified surface name does not exist in the LandXML file, this function will create an empty surface in the specified database. |
|  | [CreateFromTin](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b8629658-cf3b-476f-1d5e-71ab96a15b33.htm) | Creates a new instance of a TinSurface from a specified TIN file, and adds it to the specified database. |
|  | [CreateSnapshot](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f353eb67-d852-6b49-ef7f-a47e0fd22906.htm) | Creates a snapshot that contains the current state of points and triangles resulting from previous Surface operations. A snapshot can improve the performance of Surface builds from subsequent operations.  (Inherited from [Surface](Surface.md)) |
|  | [CreateSolidsAtDepth](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/06c63398-d242-6df1-cf90-c83e009ed827.htm) | Generate a solid with constant depth from a surface |
|  | [CreateSolidsAtDepthToFile](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3683fe29-a518-e696-630a-c94dbea61c4c.htm) | Generate a solid with constant depth from a surface and save solid to file |
|  | [CreateSolidsAtFixedElevation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/103af452-ac5b-42bb-fe6c-9e7fe551dd5f.htm) | Generate a solid at certain elevation from a surface |
|  | [CreateSolidsAtFixedElevationToFile](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/93afb64f-9981-4e3e-835d-b404df1b6a96.htm) | Generate a solid at elevation from a surface and save solid to file |
|  | [CreateSolidsAtSurface](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e9cd7813-7006-1e70-87b1-0abb8b3bdeca.htm) | Generate a solid at intersection of two surfaces. |
|  | [CreateSolidsAtSurfaceToFile](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4343c668-cdb4-7833-4584-c94380192d76.htm) | Generate a solid at elevation from a surface and save solid to file |
|  | [DeleteLine](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b9e98a20-2248-8d87-5dcd-5b36b0e7b814.htm) | Deletes a line from the TinSurface object. |
|  | [DeleteLines](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2e3bd0eb-c9a6-1e6e-dbba-27993b3a4344.htm) | Deletes multiple lines from the TinSurface object. |
|  | [DeleteVertex](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1bcf3dc7-614b-b4f3-2d9c-bedb0d0d4976.htm) | Deletes a vertex from the TinSurface object. |
|  | [DeleteVertices](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1915a769-f878-754b-6d63-14b7edf7cac0.htm) | Deletes multiple vertices from the TinSurface object. |
|  | [ExportToDEM(String, String, Double, ExportDetermineElevationType)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6a2875ee-6dd8-8b67-9cac-bc4c15240b4b.htm) | Exports the Surface to a DEM file.  (Inherited from [Surface](Surface.md)) |
|  | [ExportToDEM(String, String, Double, ExportDetermineElevationType, Boolean, Single)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a5752b4b-0443-9830-c4df-b07717df59a6.htm) | Exports the surface to a DEM file, with an optional custom value for null elevation.  (Inherited from [Surface](Surface.md)) |
|  | [ExtractBorder](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2eaac15d-3cda-a958-5a52-5bbb1376f17a.htm) | Extracts the surface border information from the terrain surface. |
|  | [ExtractContours(Double)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e83abd89-1f4b-b156-e481-2ca315ed2e7a.htm) | Extracts the surface contour information from the terrain surface at a specified elevation interval. |
|  | [ExtractContours(Double, ContourSmoothingType, Int32)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5a3c3b87-724c-a479-e9c4-be984c202d57.htm) | Extracts the surface contour information from the terrain surface at a specified elevation interval with smoothing. |
|  | [ExtractContours(Double, Double, Double)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7afb03b3-19e1-4ad2-8ffd-82e9e25a4ad2.htm) | Extracts the surface contour information from the terrain surface at a specified elevation range and interval. |
|  | [ExtractContours(Double, Double, Double, ContourSmoothingType, Int32)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/00416034-36e1-9e09-7152-690e3bf2314d.htm) | Extracts the surface contour information from the terrain surface at a specified elevation range and interval with smoothing. |
|  | [ExtractContoursAt(Double)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6a085cdc-95d2-bab7-0a9b-a551f5ce6064.htm) | Extracts the surface contour information from the terrain surface at a specified elevation. |
|  | [ExtractContoursAt(Double, ContourSmoothingType, Int32)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4f6a318c-b312-c75b-6dbf-70b73894df69.htm) | Extracts the surface contour information from the terrain surface at a specified elevation with smoothing. |
|  | [ExtractGridded](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f6c1e8aa-b793-4430-480f-def5dea7b15c.htm) | Extracts the surface grid information from the terrain surface. |
|  | [ExtractMajorContours(SurfaceExtractionSettingsType)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/664ace4f-30ad-c0c9-82b5-196e78344f20.htm) | Extracts the surface major contour information from the terrain surface. |
|  | [ExtractMajorContours(SurfaceExtractionSettingsType, ContourSmoothingType, Int32)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c9575ce4-3a58-fc38-de50-937ccb3a14f5.htm) | Extracts the surface major contour information from the terrain surface. |
|  | [ExtractMinorContours(SurfaceExtractionSettingsType)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c38d78c6-c396-3fd6-0bc1-fb2b6551dbb4.htm) | Extracts the surface minor contour information from the terrain surface. |
|  | [ExtractMinorContours(SurfaceExtractionSettingsType, ContourSmoothingType, Int32)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/291a2d42-48a4-098a-fa7b-bf81d741d8a5.htm) | Extracts the surface minor contour information from the terrain surface. |
|  | [ExtractWatershed](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b216e104-5959-c043-1e46-2d14cbb6fb6b.htm) | Extracts the surface watershed information from the terrain surface. |
|  | [FindDirectionAtXY](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/41133b36-f826-6cf1-ea52-5a556458f81a.htm) | Gets the direction of the Surface at the specified location (x, y).  (Inherited from [Surface](Surface.md)) |
|  | [FindEdgeAtXY](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/081cd14d-3785-5c41-3cda-17e8e22b9351.htm) | Finds the closest TinSurfaceEdge near location (x, y). |
|  | [FindElevationAtXY](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d280ff4f-4c4b-f910-7a27-0e787a43448f.htm) | Gets the elevation of the Surface at the specified location (x, y).  (Inherited from [Surface](Surface.md)) |
|  | [FindPointsAlongLine](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/962a65c6-6412-b394-032e-ab337e4cb6f1.htm) | Gets the points on the surface along the specified line segment.  (Inherited from [Surface](Surface.md)) |
|  | [FindSlopeAtXY](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e5c36ead-3bfd-3d7c-a9cd-4e685ebcaede.htm) | Gets the slope of the Surface at the specified location (x, y).  (Inherited from [Surface](Surface.md)) |
|  | [FindTriangleAtXY](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8b567439-3b5b-78ab-ead7-d1195eb79444.htm) | Finds the TinSurfaceTriangle which contains location (x, y). |
|  | [FindVertexAtXY](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/33cc949e-8066-9565-a553-73086bac553c.htm) | Finds the closest TinSurfaceVertex near location (x, y). |
|  | [GetBoundedVolumes(Point3dCollection)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/00997bc6-c556-37ec-1d9a-1d4a4eaaa9c6.htm) | Calculates the volume of an area defined by several points.  (Inherited from [Surface](Surface.md)) |
|  | [GetBoundedVolumes(Point3dCollection, Double)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a92d548d-c6f2-2b6a-75fb-05132034b390.htm) | Calculate the volume of an area defined by several points.  (Inherited from [Surface](Surface.md)) |
|  | [GetGeneralProperties](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7c4ef3db-a36c-e306-4664-3fb67f388f08.htm) | Gets the general properties of the surface.  (Inherited from [Surface](Surface.md)) |
|  | [GetIntersectionPoint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5fe781e7-9605-cf6f-e158-128acc988e5a.htm) | Gets the intersection point with surface by the specified point and vector.  (Inherited from [Surface](Surface.md)) |
|  | [GetReferenceInfo](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e00188ee-9ed6-8663-c7f5-cbc64fdc2399.htm) | For Data Shortcut reference entity (IsReferenceObject == true), gets the entity's reference information.  (Inherited from [Entity](Entity.md)) |
|  | [GetTerrainProperties](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/651ec28b-2a63-7ebb-9cc4-9eb023c83118.htm) | Gets the Terrain properties of the surface. |
|  | [GetTinProperties](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/99cb1af1-85a9-6b64-3a21-072d64ccb471.htm) | Gets the TIN properties of the surface. |
|  | [GetTriangles](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7b0cc1ae-c036-49a5-5a91-38192e3bcc6d.htm) | Gets all the vertices in the TinSurface. |
|  | [GetVerticesInsideBorder](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0abd56d4-84b9-53bd-a2ed-19ee6afd29fd.htm) | Gets an array that contains all the TinSurfaceVertex objects inside the border specified by a Point3d collection. |
|  | [GetVerticesInsideBorderRandom](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d028e822-e8ac-2504-9dd2-39a303745944.htm) | Gets an array that contains a random selection of TinSurfaceVertex objects inside the border specified by a Point3d collection. |
|  | [GetVerticesInsidePolylines](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f309c764-5b97-7377-3299-3ba467c74892.htm) | Gets an array that contains all the TinSurfaceVertex objects inside the polyline. |
|  | [GetVerticesInsidePolylinesRandom](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c48a15e2-4523-ea30-23d3-2709757591f3.htm) | Gets an array that contains a random sample of TinSurfaceVertex objects inside the polyline. |
|  | [IdentifyFeatureTypeAtXY](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7ddeea66-3148-7d0b-095a-7089e2849477.htm) | Identifies the specific surface feature (triangle, edge, vertex) at a specified point. |
|  | [MinimizeFlatAreas](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/57e5a3c4-6351-12b4-d8b0-4a7817409f79.htm) | Minimizes flat areas in a surface. |
|  | [MoveVertex](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f243b60d-0efb-3b72-a52c-84ab1cde7b22.htm) | Moves a vertex in the TinSurface object on the XY plane. |
|  | [PasteSurface](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/329508c0-2e0e-5cb6-1279-64666ec5a926.htm) | Pastes a surface into the current surface. |
|  | [RaiseSurface](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/add56da1-c125-f9ad-103f-c8945e1a61af.htm) | Raises or lowers the surface. |
|  | [RaiseVertices](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3202a3b0-fa8d-1d45-8ab4-6afe24c54cc5.htm) | Raises or lowers multiple vertices in the TinSurface object. |
|  | [Rebuild](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9cff6ee7-dd4a-24d5-6f93-d69ee4eb02d4.htm) | Rebuilds the surface by processing all the operations one by one in the list.  (Inherited from [Surface](Surface.md)) |
|  | [RebuildSnapshot](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f90f996a-7889-d99b-eacb-80d2d9fc3d2a.htm) | Rebuilds the snapshot for the surface.  (Inherited from [Surface](Surface.md)) |
|  | [RemoveSnapshot](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/24ca15c9-24d8-8d55-c05f-06778323991b.htm) | Removes the existing snapshot for the surface.  (Inherited from [Surface](Surface.md)) |
|  | [SampleElevations(ObjectId)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ffa5d090-d403-1cf2-fa84-e5959063f7f7.htm) | Gets the sampled points along a curve entity. |
|  | [SampleElevations(Point3d, Point3d)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/bef98188-ca45-883f-3f80-15755f33a200.htm) |  |
|  | [SetVertexElevation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/66ca2e1d-a709-33e8-7bcb-0bf64ec6af50.htm) | Sets the elevation of a vertex in the TinSurface object. |
|  | [SetVerticesElevation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/215582d3-1723-0a6b-8016-45ef2e6c7306.htm) | Sets the elevation of multiple vertices in the TinSurface object. |
|  | [SimplifySurface](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5084ae8c-a037-6751-81e6-a7165f009ca1.htm) | Reduces the number of points on TIN surface, making the surface file smaller and easier to process. |
|  | [SmoothSurfaceByKriging](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0140a04b-3783-1416-8ee2-f6167185309c.htm) | Smooths the surface using the Kriging method. |
|  | [SmoothSurfaceByNNI](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d06210e8-704a-c0a4-c618-e7a8fd82955f.htm) | Smooths the surface using the Natural Neighbor Interpolation (NNI) method. |
|  | [SwapEdge](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1f41783c-002f-b893-bb28-a188fcc25c9d.htm) | Swaps edges in order to change the direction of two triangle faces in a surface model. |

## Remarks

A TIN surface is formed by triangulating an arbitrary set of points.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
