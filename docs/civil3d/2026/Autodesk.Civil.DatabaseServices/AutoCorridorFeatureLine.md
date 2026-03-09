A corridor feature line is a connected series of points along a corridor created by joining those points from each assembly that share a particular code. Feature lines are used to build the 3D model of a corridor.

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
                    [Autodesk.Civil.DatabaseServicesFeature](Feature.md)\
                      [Autodesk.Civil.DatabaseServicesFeatureLine](FeatureLine.md)\
                        Autodesk.Civil.DatabaseServicesAutoCorridorFeatureLine\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public class AutoCorridorFeatureLine : FeatureLine
```

#### VB

```
Public Class AutoCorridorFeatureLine
	Inherits FeatureLine
```

#### C++

```
public ref class AutoCorridorFeatureLine : public FeatureLine
```

The AutoCorridorFeatureLine type exposes the following members.

## Constructors

|  | Name | Description |
| --- | --- | --- |
|  | [AutoCorridorFeatureLine](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/61b08c44-64e0-00dd-720f-90e60c4d00a3.htm) | Initializes a new instance of the AutoCorridorFeatureLine class |

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Application](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6c8eb140-7eee-7c6f-e283-52289fa12db1.htm) | Gets the Application. Not currently implemented.  (Inherited from [Entity](Entity.md)) |
|  | [CorridorFeaturelineBaselineName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7ef1b0c0-aa24-5745-8b08-4ceb6b3486c9.htm) | Gets the corridor feature line baseline name |
|  | [CorridorFeaturelineCode](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9366f090-43db-994d-a8d8-ca4171554f87.htm) | Gets the corridor feature line code |
|  | [CorridorFeaturelineRegionName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9d614213-1875-8951-b4c0-258185cc3c18.htm) | Gets the Corridor Featureline Region Name |
|  | [CorridorFeaturelineSide](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/46174ff8-2f45-db31-0783-2cc23a06d03c.htm) | Gets the Corridor Featureline Side |
|  | [CorridorName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c4ba81e1-ca90-4219-6a61-d3ebad04c668.htm) | Gets the corridor name |
|  | [CreateFeatureLineDynamicLink](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ac1d7eee-2061-2841-06d9-391ae9a481f6.htm) | Gets the create feature line Dybamic Link |
|  | [CurvesCount](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/49d90ff2-7ebf-dbe7-cd5f-6d61541f34e3.htm) | Gets the FeatureLine's curve count.  (Inherited from [FeatureLine](FeatureLine.md)) |
|  | [Description](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/751d9a84-e54f-fe00-8ed3-fcd5e0a052f1.htm) | Gets or sets the Entity object's description.  (Inherited from [Entity](Entity.md)) |
|  | [DisplayName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2629052f-fc61-f600-baa0-f5bc5ba3e4c7.htm) | Gets the Entity object's display name.  (Inherited from [Entity](Entity.md)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/af463576-0cf6-322d-27b6-7eb56f9e669f.htm) | Gets the Document. Not currently implemented.  (Inherited from [Entity](Entity.md)) |
|  | [ElevationPointsCount](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/18db423b-2ac3-bab8-86a5-d1a44f3b0e1a.htm) | Gets the FeatureLine's Elevation Points count.  (Inherited from [FeatureLine](FeatureLine.md)) |
|  | [FeatureLineEndCriteriaBeadStation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/851674fb-0ba3-efd1-cb91-a9f741e62b15.htm) | Gets the Feature Line End Criteria Bead Station |
|  | [FeatureLineStartCriteriaBeadStation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7c6730b3-f370-c19b-e838-d290f327d625.htm) | Gets Feature Line Start Criteria Bead Station |
|  | [FingerPrint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ae0e32a3-5a2e-2e79-5ea4-0fb99e170476.htm) | Gets or sets FingerPrint of the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [FolderId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b239e15-c3a2-eda5-2a3a-5c9c40d54078.htm) | Gets the folder ObjectId of the Entity Returns ObjectId::Null if the Entity is located in root folder  (Inherited from [Entity](Entity.md)) |
|  | [IsCWSReferenceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/baa311eb-b969-c6a7-36fb-35b50fec725e.htm) | Gets whether the Entity is a Civil Worksharing reference object. A Civil Worksharing reference object is a Civil object shared to Shared Space. It is not editable. But it can be updated to the new version in the Shared Space.  (Inherited from [Entity](Entity.md)) |
|  | [IsCWSSourceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a4314eed-319f-dcb5-71df-2c94f905762a.htm) | Gets whether the Entity is a Civil Worksharing source object. A Civil Worksharing source object is a Civil object shared to Shared Space. It is editable and can be updated to Shared Space.  (Inherited from [Entity](Entity.md)) |
|  | [IsEditable](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/60f1abfb-7e4b-4a8b-ab36-4bf7984b473d.htm) | Gets the value indicates whether the Feature derived entity (Alignment,Profile,etc) is editable.  (Inherited from [Feature](Feature.md)) |
|  | [IsPartialReferenceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/230a34c2-321a-1d9e-410f-6b68cd8b9e00.htm) | Gets whether the surface is partial reference surface.  (Inherited from [Entity](Entity.md)) |
|  | [IsReadOnlyReferenceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b13576f-032f-00cb-6608-e8d296d4aff2.htm) | Gets whether the Entity is a readonly reference object. A readonly reference object is either a data shortcut referece object or a Civil Worksharing reference object.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferencedSourceExisting](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fe81e385-4784-0d7e-5f43-62b35e998727.htm) | For reference object (IsReferenceObject == true), it will try to get its source entity while opening a drawing. This indicates whether the reference object has source entity.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferenceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fe937bd1-a2fb-247f-77dd-bc9792126591.htm) | Gets whether the Entity is a reference object. A reference object is located in another drawing, and linked using a data shortcut or Vault. If the entity is native to the current drawing this property returns false; if it is being referenced via data shortcuts or AutoCAD Vault it returns true.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferenceStale](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/68011554-3b75-81b6-8b4a-d44de36e91c2.htm) | For reference objects (IsReferenceObject == true), gets whether the Entity object's reference is stale.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferenceSubObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ec05972c-a5c2-60a0-4d73-e1e090481e43.htm) | For reference objects (IsReferenceObject == true), gets whether the Entity is a reference subobject. For example, when iterating through the structure of a pipe network referenced from another drawing, this property is true for each entity.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferenceValid](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/14ccd879-453f-ac71-9ee7-9ea6aa76f24f.htm) | For reference objects (IsReferenceObject == true), gets whether the Entity object's reference is valid.  (Inherited from [Entity](Entity.md)) |
|  | [IsUsed](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/58470582-4e3c-e5af-7ca7-6e63c595c5e9.htm) | Gets whether the style is used by other objects in the current drawing.  (Inherited from [Entity](Entity.md)) |
|  | [Length2D](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f8ebc635-911c-367c-051a-b60dd5dff636.htm) | Gets the FeatureLine's 2D length.  (Inherited from [FeatureLine](FeatureLine.md)) |
|  | [Length3D](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/93258ed7-5f70-4cd4-f156-92e8fc4bbfd6.htm) | Gets the FeatureLine's 3D length.  (Inherited from [FeatureLine](FeatureLine.md)) |
|  | [MaxElevation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9b4e0856-9d17-3bef-8072-31b2b6adf8e1.htm) | Gets the FeatureLine's maximum elevation.  (Inherited from [FeatureLine](FeatureLine.md)) |
|  | [MaxGrade](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/db784665-506e-5238-4fca-1859b73bffb6.htm) | Gets the FeatureLine's maximum grade.  (Inherited from [FeatureLine](FeatureLine.md)) |
|  | [MinElevation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/054cd244-71ef-dbb3-52df-258aff6dcd92.htm) | Gets the FeatureLine's minimal elevation.  (Inherited from [FeatureLine](FeatureLine.md)) |
|  | [MinGrade](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/923f22f0-349e-4ffc-47e8-8037bafae768.htm) | Gets the FeatureLine's minimal grade.  (Inherited from [FeatureLine](FeatureLine.md)) |
|  | [Name](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/124ec750-1b7b-7c09-e65d-5967901a0606.htm) | Gets or sets the Entity object's name.  (Inherited from [Entity](Entity.md)) |
|  | [PIPointsCount](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2b7951af-658b-fd03-a352-f6ee12d3de5e.htm) | Gets the FeatureLine's PI Points count.  (Inherited from [FeatureLine](FeatureLine.md)) |
|  | [PointsCount](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cac03690-677c-4893-8c02-f259f7c6d304.htm) | Gets the FeatureLine's points count, including PI Points and Elevation Points.  (Inherited from [FeatureLine](FeatureLine.md)) |
|  | [RelativeSurfaceId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fdfedb17-0d85-8a82-a869-d0474037ed21.htm) | Gets or sets the Featureline's relative surface Id.  (Inherited from [FeatureLine](FeatureLine.md)) |
|  | [ShowToolTip](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c92ebb30-3209-0eb4-00f6-5fe43986f900.htm) | Gets or sets whether to show tooltips for the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [SiteId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/86c594c6-3c11-7498-20b7-3f6ea02fc5e0.htm) | Gets the ObjectId of the Site which FeatureLine belongs to.  (Inherited from [FeatureLine](FeatureLine.md)) |
|  | [StyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b52986c7-1114-1d7d-1fb5-8c925239e48d.htm) | sets the FeatureLine's style Id.  (Inherited from [FeatureLine](FeatureLine.md)) |
|  | [StyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6df1619f-a08b-8e41-8c62-360ff756742e.htm) | Gets or sets the Featureline's style name.  (Inherited from [FeatureLine](FeatureLine.md)) |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [AssignElevationsFromSurface](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2cf9f2d8-68fc-4ad0-0ea3-176571f51217.htm) | Assigns elevations from surface.  (Inherited from [FeatureLine](FeatureLine.md)) |
|  | [ComputeFingerPrint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cb83fa6b-3ad5-fb58-59d8-b6d75ecc0da9.htm) | Compute FingerPrint of the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [DeleteElevationPoint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f51e9c50-6e52-b948-d548-1d252eaa27c4.htm) | Deletes an elevation point along the FeatureLine.  (Inherited from [FeatureLine](FeatureLine.md)) |
|  | [DeleteElevationPoints](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3432e8e5-9a48-86c2-7282-5915cc951f94.htm) | Deletes elevation points along the FeatureLine.  (Inherited from [FeatureLine](FeatureLine.md)) |
|  | [DeletePIPoint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/134feb08-9109-2d4f-2890-c09cb4bf7734.htm) | Deletes a PI point along the FeatureLine.  (Inherited from [FeatureLine](FeatureLine.md)) |
|  | [DetachCorridor](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/13d3856e-a776-d994-b8c6-be0856bbc780.htm) | Detaches the corrioor from the auto corridor feature line |
|  | [ExtendWithFixedCurve(Boolean, Point3d)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/92121f89-fdbe-8332-62fd-2f697634ab63.htm) | Extends the feature line with a curved arc segment to the specified target point. This method adds a new fixed arc segment to either the beginning or end of the feature line, creating a smooth curve from the current start/end point to the specified target point. The arc is automatically calculated based on the current tangent direction and target point. The method determines the optimal arc geometry to create a smooth transition.  (Inherited from [FeatureLine](FeatureLine.md)) |
|  | [ExtendWithFixedCurve(Boolean, Point3d, Point3d)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0802caa9-645d-05af-bc83-ef1f6c7f45ae.htm) | Extends the feature line with a curved arc segment defined by three points. This method adds a new fixed arc segment to either the beginning or end of the feature line, creating a smooth curve that passes through the specified second point and ends at the target point. The arc is calculated using the three-point arc definition method, providing precise control over the arc's curvature and direction. This is useful when you need to create arcs with specific geometric constraints.  (Inherited from [FeatureLine](FeatureLine.md)) |
|  | [ExtendWithFixedLine(Boolean, Point3d)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/008b6689-097a-a058-72ed-9452e4ab3708.htm) | Extends the feature line with a straight line segment to the specified target point. This method adds a new fixed linear segment to either the beginning or end of the feature line, connecting the current start/end point to the specified target point. The extension creates a fixed line segment that becomes part of the feature line's geometry. This is useful for extending feature lines to specific coordinates or connecting to other objects.  (Inherited from [FeatureLine](FeatureLine.md)) |
|  | [ExtendWithFixedLine(Boolean, Double)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/34a93389-db51-2c43-8300-4547ef1981a9.htm) | Extends the feature line with a straight line segment of specified length. This method adds a new fixed linear segment to either the beginning or end of the feature line, extending in the current direction by the specified distance. The extension direction is determined by the tangent direction at the start or end point. For smoothed feature lines, the extension follows the smoothed curve's tangent direction.  (Inherited from [FeatureLine](FeatureLine.md)) |
|  | [Get3dDistanceAtPoint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5abcb653-a900-b107-68b1-ae562387852c.htm) | Gets the 3d distance at given point along the FeatureLine.  (Inherited from [FeatureLine](FeatureLine.md)) |
|  | [GetBulge](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/65080753-4e61-fceb-9176-1402a1b262a7.htm) | Gets the bulge at the index of feature line's segment.  (Inherited from [FeatureLine](FeatureLine.md)) |
|  | [GetCurveRadius](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c7b08af3-2671-2283-909a-e834ea018798.htm) | Gets the radius at the index of feature line's curve.  (Inherited from [FeatureLine](FeatureLine.md)) |
|  | [GetDeflectionAngleAtPoint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/496d9568-86b2-e00d-6895-727e277c586b.htm) | Gets the deflection angle in radians at given point along the FeatureLine.  (Inherited from [FeatureLine](FeatureLine.md)) |
|  | [GetGradeInAtPoint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/14a3d2c0-1804-0d15-9f1d-e3d024e7c827.htm) | Gets the in grade at given point along the FeatureLine.  (Inherited from [FeatureLine](FeatureLine.md)) |
|  | [GetGradeOutAtPoint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/041c71b4-44b3-4286-7f13-53a2ab87c1d8.htm) | Gets the out grade at given point along the FeatureLine.  (Inherited from [FeatureLine](FeatureLine.md)) |
|  | [GetPointRelativeElevation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6f2ca60b-ae4f-4c27-e1c5-812520d7b720.htm) | Returns the point's elevation, depending on the absolute or relative mode. Use the IsElevationRelativeToSurface() method to determine the elevation type.  (Inherited from [FeatureLine](FeatureLine.md)) |
|  | [GetPoints](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/350d01d2-18e4-ab26-5152-3484863e1fbd.htm) | Gets the feature line points by type.  (Inherited from [FeatureLine](FeatureLine.md)) |
|  | [GetReferenceInfo](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e00188ee-9ed6-8663-c7f5-cbc64fdc2399.htm) | For Data Shortcut reference entity (IsReferenceObject == true), gets the entity's reference information.  (Inherited from [Entity](Entity.md)) |
|  | [InsertElevationPoint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b6f07893-d316-333c-f4ea-a56669293b52.htm) | Inserts an elevation point along the FeatureLine.  (Inherited from [FeatureLine](FeatureLine.md)) |
|  | [InsertElevationPoints](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9d571fce-65fd-be1c-334b-821e4f98f18a.htm) | Inserts multiple elevation points along the FeatureLine.  (Inherited from [FeatureLine](FeatureLine.md)) |
|  | [InsertPIPoint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/618cb9b0-c917-f14b-13b7-ebccd6c44329.htm) | Inserts a PI point along the FeatureLine.  (Inherited from [FeatureLine](FeatureLine.md)) |
|  | [IsElevationRelativeToSurface](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4d444fe8-b243-2ffe-231a-5637acdb1b1a.htm) | Gets whether the point's elevation is absolute, or relative to the surface. Returns true when it's relative to the surface, false when it's an absolute elevation.  (Inherited from [FeatureLine](FeatureLine.md)) |
|  | [ReAttachCorridor](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f7324afa-44d1-b229-0037-43428b69d754.htm) | Reattaches the corridor the the auto corridor feature line |
|  | [SetBulge](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0efe77dd-cceb-faaa-32d2-f91e1a9e7acb.htm) | Sets the bulge at the index of feature line's segment.  (Inherited from [FeatureLine](FeatureLine.md)) |
|  | [SetCurveRadius](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/edae4b9d-836a-da1a-cada-9bf4f64ec289.htm) | Sets the radius at the index of feature line's curve.  (Inherited from [FeatureLine](FeatureLine.md)) |
|  | [SetPointElevation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f285572e-698e-a8b0-e6d4-75389c94077e.htm) | Set an elevation to existing Feature Point.  (Inherited from [FeatureLine](FeatureLine.md)) |
|  | [SetPointRelativeElevation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2c5cf679-47ad-4e58-7ae4-5ab3190675d5.htm) | Sets a point's elevtion, with the elevation value specified either as an absolute elevation, or a relative to surface elevation.  (Inherited from [FeatureLine](FeatureLine.md)) |
|  | [SourceObjectName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/88462c96-e2ef-396c-36ed-bd6dd0d01f23.htm) | Gets the Source Object Name |

## Example

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
