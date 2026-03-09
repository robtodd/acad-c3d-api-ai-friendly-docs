Used to display cross sectional data for both existing and finished ground along a sampled cross section line at any given station along a horizontal alignment.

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
                    [Autodesk.Civil.DatabaseServicesGeoEntity](GeoEntity.md)\
                      [Autodesk.Civil.DatabaseServicesGraph](Graph.md)\
                        Autodesk.Civil.DatabaseServicesSectionView\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public class SectionView : Graph
```

#### VB

```
Public Class SectionView
	Inherits Graph
```

#### C++

```
public ref class SectionView : public Graph
```

The SectionView type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Application](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6c8eb140-7eee-7c6f-e283-52289fa12db1.htm) | Gets the Application. Not currently implemented.  (Inherited from [Entity](Entity.md)) |
|  | [Bands](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/52e75550-e319-407a-aa0a-d1ebdbce40cd.htm) | Gets the collection of the data band sets for the SectionView. |
|  | [Description](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/751d9a84-e54f-fe00-8ed3-fcd5e0a052f1.htm) | Gets or sets the Entity object's description.  (Inherited from [Entity](Entity.md)) |
|  | [DisplayName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2629052f-fc61-f600-baa0-f5bc5ba3e4c7.htm) | Gets the Entity object's display name.  (Inherited from [Entity](Entity.md)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/af463576-0cf6-322d-27b6-7eb56f9e669f.htm) | Gets the Document. Not currently implemented.  (Inherited from [Entity](Entity.md)) |
|  | [ElevationMax](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d6682f29-bae9-dbdd-2b62-62a330afc65d.htm) | Gets or sets the maximum elevation of the section view. |
|  | [ElevationMin](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c486930a-38f4-7df2-d017-f5f5bbe20353.htm) | Gets or sets the minimum elevation of the section view. |
|  | [FingerPrint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ae0e32a3-5a2e-2e79-5ea4-0fb99e170476.htm) | Gets or sets FingerPrint of the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [FolderId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b239e15-c3a2-eda5-2a3a-5c9c40d54078.htm) | Gets the folder ObjectId of the Entity Returns ObjectId::Null if the Entity is located in root folder  (Inherited from [Entity](Entity.md)) |
|  | [GraphOverrides](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/455a8b24-8ab5-6c02-af1e-6d962978605d.htm) | Gets the collection of the section override data that belong to the section view. |
|  | [IsCWSReferenceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/baa311eb-b969-c6a7-36fb-35b50fec725e.htm) | Gets whether the Entity is a Civil Worksharing reference object. A Civil Worksharing reference object is a Civil object shared to Shared Space. It is not editable. But it can be updated to the new version in the Shared Space.  (Inherited from [Entity](Entity.md)) |
|  | [IsCWSSourceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a4314eed-319f-dcb5-71df-2c94f905762a.htm) | Gets whether the Entity is a Civil Worksharing source object. A Civil Worksharing source object is a Civil object shared to Shared Space. It is editable and can be updated to Shared Space.  (Inherited from [Entity](Entity.md)) |
|  | [IsElevationRangeAutomatic](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7bfc8687-dd37-9191-c360-9611c3f2b47a.htm) | Gets or sets whether elevation range is selected to automatic. |
|  | [IsOffsetRangeAutomatic](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/15a0f9b7-2c96-e88d-49c0-84c9871a60c9.htm) | Gets or sets whether offset range is selected to automatic. |
|  | [IsPartialReferenceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/230a34c2-321a-1d9e-410f-6b68cd8b9e00.htm) | Gets whether the surface is partial reference surface.  (Inherited from [Entity](Entity.md)) |
|  | [IsReadOnlyReferenceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b13576f-032f-00cb-6608-e8d296d4aff2.htm) | Gets whether the Entity is a readonly reference object. A readonly reference object is either a data shortcut referece object or a Civil Worksharing reference object.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferencedSourceExisting](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fe81e385-4784-0d7e-5f43-62b35e998727.htm) | For reference object (IsReferenceObject == true), it will try to get its source entity while opening a drawing. This indicates whether the reference object has source entity.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferenceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fe937bd1-a2fb-247f-77dd-bc9792126591.htm) | Gets whether the Entity is a reference object. A reference object is located in another drawing, and linked using a data shortcut or Vault. If the entity is native to the current drawing this property returns false; if it is being referenced via data shortcuts or AutoCAD Vault it returns true.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferenceStale](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/68011554-3b75-81b6-8b4a-d44de36e91c2.htm) | For reference objects (IsReferenceObject == true), gets whether the Entity object's reference is stale.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferenceSubObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ec05972c-a5c2-60a0-4d73-e1e090481e43.htm) | For reference objects (IsReferenceObject == true), gets whether the Entity is a reference subobject. For example, when iterating through the structure of a pipe network referenced from another drawing, this property is true for each entity.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferenceValid](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/14ccd879-453f-ac71-9ee7-9ea6aa76f24f.htm) | For reference objects (IsReferenceObject == true), gets whether the Entity object's reference is valid.  (Inherited from [Entity](Entity.md)) |
|  | [IsUsed](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/58470582-4e3c-e5af-7ca7-6e63c595c5e9.htm) | Gets whether the style is used by other objects in the current drawing.  (Inherited from [Entity](Entity.md)) |
|  | [Location](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1e9fb618-4201-9021-447e-e133003e3c08.htm) | Gets or sets the location of the graph.  (Inherited from [Graph](Graph.md)) |
|  | [Name](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/124ec750-1b7b-7c09-e65d-5967901a0606.htm) | Gets or sets the Entity object's name.  (Inherited from [Entity](Entity.md)) |
|  | [OffsetLeft](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d87c0438-d096-51cc-776a-92511ed4d50d.htm) | Gets or sets the left offset of the section view. |
|  | [OffsetRight](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6f10803d-5f12-d2d8-5a17-b1c642cad81d.htm) | Gets or sets the right offset of the section view. |
|  | [ParentEntityId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/dbed0efc-c3f0-5727-ad82-84d382dfed29.htm) | **Obsolete.**  Gets the ObjectId of the parent Entity. |
|  | [ProfileGradePoints](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b97d38a2-a276-8d82-e824-e45d2d4e904f.htm) | Gets the collection of the profile grade points for the SectionView. |
|  | [SampleLineId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f32a9b86-638f-6c37-f213-a836137878a3.htm) | Gets the ObjectId of the sample line id (aka: ParentEntityId). |
|  | [SectionViewGroupName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7a62b8a0-5c6c-dcd4-6188-b304212cb3d9.htm) | Gets the name of the section view group |
|  | [ShowToolTip](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c92ebb30-3209-0eb4-00f6-5fe43986f900.htm) | Gets or sets whether to show tooltips for the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [StyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c5b84105-3bbd-4753-4453-232143bc8a6a.htm) | Gets or sets the section view style.  (Overrides [EntityStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8ca3cbb7-8f41-cfb4-e030-d60289478846.htm)) |
|  | [StyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b642b40-2d4b-1d6b-ed7d-97cd645ade91.htm) | Gets or sets the Entity object's style name.  (Inherited from [Entity](Entity.md)) |
|  | [VolumeTables](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/dfb346d9-3a1b-4d45-db10-9bc4a5f5c44c.htm) | Gets the collection of the volume table for the SectionView. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [ComputeFingerPrint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cb83fa6b-3ad5-fb58-59d8-b6d75ecc0da9.htm) | Compute FingerPrint of the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [Create](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9911016a-842d-c899-5bb0-bf09bdc9db18.htm) | Creates a new section view from a specified sample line. |
|  | [FindOffsetAndElevationAtXY](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1986b41c-b479-7c91-bc9d-419c16bcf608.htm) | Finds the offset and elevation values at the given X,Y coordinate. |
|  | [FindXYAtOffsetAndElevation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/82636d8e-7f53-8d63-6539-25b6e77ebd41.htm) | Finds the X,Y coordinate for the given section and elevation. |
|  | [GetPipeSectionLabelIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/66fa1521-40c1-c4b8-5c3f-3de97cf964fa.htm) | Gets an ObjectIdCollection of all the PipeSectionLabel objects in the SectionView. |
|  | [GetReferenceInfo](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e00188ee-9ed6-8663-c7f5-cbc64fdc2399.htm) | For Data Shortcut reference entity (IsReferenceObject == true), gets the entity's reference information.  (Inherited from [Entity](Entity.md)) |
|  | [GetSectionCorridorPointLabelGroupIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d2e243ea-98f9-aad2-cb18-f40e254546fc.htm) | Gets the ObjectIdCollection of all the SectionCorridorPointLabelGroup objects in the SectionView. |
|  | [GetSectionCrossingLabelIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d481a1b5-a593-e15c-075c-d0f08f675147.htm) | Gets an ObjectIdCollection of the CrossingSectionLabels in the SectionView. |
|  | [GetSectionGradeBreakLabelGroupIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c8e07ed6-5443-19a2-5ad8-aa58914ef8f5.htm) | Gets the ObjectIdCollection of all the SectionGradeBreakLabelGroup objects in the SectionView. |
|  | [GetSectionMinorOffsetLabelGroupIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f7deb011-836f-cee1-99cf-3e541ab77ff7.htm) | Gets an ObjectIdCollection of all the SectionMinorOffsetLabelGroup objects in the SectionView. |
|  | [GetSectionOffsetLabelGroupIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b46dff74-b816-db0a-d8c8-92f0c43a1cad.htm) | Gets an ObjectIdCollection of all the SectionOffsetLabelGroup objects in the SectionView. |
|  | [GetSectionProjectionLabelIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c04622d9-d995-7fab-e256-f77382ddbaa1.htm) | Gets an ObjectIdCollection of the SectionProjectionLabels in the SectionView. |
|  | [GetSectionSegmentLabelGroupIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/51abe533-9450-9f7d-4f5a-e03d5c9f321c.htm) | Gets an ObjectIdCollection of all the SectionSegmentLabelGroup objects in the SectionView. |
|  | [GetSectionViewDepthLabelIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d19d08fe-6570-21d8-51d2-a4b999198e02.htm) | Gets an ObjectIdCollection of the SectionViewDepthLabels in the SectionView. |
|  | [GetSectionViewGroup](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ba128ae2-54a3-213d-573e-4eff90745d59.htm) | Gets the SectionViewGroup of current SectionView. |
|  | [GetSectionViewOffsetElevationLabelIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/61f201df-27d6-3c3a-5ec3-e591fc152fc5.htm) | Gets an ObjectIdCollection of all the SectionViewOffsetElevationLabels in the SectionView. |
|  | [GetStructureSectionLabelIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/72b9785b-c165-622f-6341-f277bd0d68c7.htm) | Gets an ObjectIdCollection of all the StructureSectionLabel objects in the SectionView. |

## Remarks

Section Views depend on a SampleLine, and are views displaying some or all of the Section objects sampled at that sample line.
This graphical view has both abscissa limits based on the length of corresponding sample line and ordinate values based
on the minimum and maximum elevations from the set of sections it is displaying.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
